#!/usr/bin/env python3
"""Painel local de nós Meshtastic recebidos via USB."""
import argparse
import json
import sqlite3
import threading
import time
from datetime import datetime
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

state = {"status": "conectando", "error": "", "nodes": {}, "channels": [], "packets": deque(maxlen=300), "chat": deque(maxlen=200), "sender": {"enabled": False, "message": "LOS Test 1", "interval": 60, "timestamp": False, "channel": 0, "destination": "^all", "sent": 0, "lastSent": None, "lastError": ""}}
lock = threading.RLock()
send_lock = threading.Lock()
db = None
radio = None

def save_node(ident, node):
    db.execute("INSERT INTO nodes(id,data) VALUES(?,?) ON CONFLICT(id) DO UPDATE SET data=excluded.data", (ident, json.dumps(node, ensure_ascii=False)))
    db.commit()

def init_db(path):
    global db
    db = sqlite3.connect(path, check_same_thread=False)
    db.execute("CREATE TABLE IF NOT EXISTS nodes (id TEXT PRIMARY KEY, data TEXT NOT NULL)")
    db.execute("CREATE TABLE IF NOT EXISTS packets (seq INTEGER PRIMARY KEY AUTOINCREMENT, data TEXT NOT NULL)")
    db.execute("CREATE TABLE IF NOT EXISTS chat (seq INTEGER PRIMARY KEY AUTOINCREMENT, data TEXT NOT NULL)")
    with lock:
        state["nodes"] = {ident: json.loads(data) for ident, data in db.execute("SELECT id,data FROM nodes")}
        state["packets"] = deque((json.loads(row[0]) for row in db.execute("SELECT data FROM packets ORDER BY seq DESC LIMIT 300")), maxlen=300)
        state["chat"] = deque((json.loads(row[0]) for row in db.execute("SELECT data FROM chat ORDER BY seq DESC LIMIT 200")), maxlen=200)

def save_chat(entry):
    with lock:
        state["chat"].appendleft(entry)
        db.execute("INSERT INTO chat(data) VALUES(?)", (json.dumps(entry, ensure_ascii=False),))
        db.commit()

def safe(obj):
    if isinstance(obj, dict):
        return {str(k): safe(v) for k, v in obj.items() if k not in ("psk", "privateKey", "publicKey")}
    if isinstance(obj, (list, tuple)): return [safe(v) for v in obj]
    if isinstance(obj, bytes): return f"<{len(obj)} bytes>"
    if obj is None or isinstance(obj, (str, int, float, bool)): return obj
    return str(obj)

def packet_id(packet):
    if isinstance(packet, dict): return packet.get("id")
    if hasattr(packet, "id"): return packet.id
    return None

def node_id(n):
    return n.get("user", {}).get("id") or (f"!{n['num']:08x}" if isinstance(n.get("num"), int) else None)

def on_node(node, interface):
    n = safe(node)
    ident = node_id(n)
    if ident:
        with lock:
            state["nodes"].setdefault(ident, {}).update(n)
            save_node(ident, state["nodes"][ident])

def on_packet(packet, interface):
    p = safe(packet)
    ident = p.get("fromId") or (f"!{p['from']:08x}" if isinstance(p.get("from"), int) else "?")
    event = {"sender": ident, "time": time.time(), "id": p.get("id"), "viaMqtt": p.get("viaMqtt"), "rxSnr": p.get("rxSnr"), "rxRssi": p.get("rxRssi"), "hopStart": p.get("hopStart"), "hopLimit": p.get("hopLimit"), "channel": p.get("channel"), "port": (p.get("decoded") or {}).get("portnum"), "raw": p}
    with lock:
        state["packets"].appendleft(event)
        n = state["nodes"].setdefault(ident, {"user": {"id": ident}})
        n["observed"] = event["time"]
        n["packetCount"] = n.get("packetCount", 0) + 1
        n["lastPacket"] = {k: v for k, v in event.items() if k not in ("raw", "sender")}
        save_node(ident, n)
        db.execute("INSERT INTO packets(data) VALUES(?)", (json.dumps(event, ensure_ascii=False),))
        db.commit()
    decoded = p.get("decoded") or {}
    if decoded.get("portnum") == "TEXT_MESSAGE_APP" and isinstance(decoded.get("text"), str) and p.get("toId") != "^all":
        save_chat({"time": event["time"], "direction": "received", "peer": ident, "text": decoded["text"], "packetId": p.get("id"), "channel": p.get("channel")})

def read_channels(iface):
    result = []
    channels = getattr(iface.localNode, "channels", None) or []
    for index, channel in enumerate(channels):
        if not channel or str(channel.role).upper() in ("0", "DISABLED"):
            continue
        settings = channel.settings
        result.append({"index": index, "name": settings.name or ("Primário" if index == 0 else f"Canal {index}"),
                       "uplink": bool(getattr(settings, "uplink_enabled", False)), "downlink": bool(getattr(settings, "downlink_enabled", False))})
    return result

def radio_loop(device):
    global radio
    from pubsub import pub
    from meshtastic.serial_interface import SerialInterface
    pub.subscribe(on_node, "meshtastic.node.updated")
    pub.subscribe(on_packet, "meshtastic.receive")
    while True:
        iface = None
        try:
            iface = SerialInterface(devPath=device) if device else SerialInterface()
            with lock:
                radio = iface
                state["channels"] = read_channels(iface)
                alert = next((c for c in state["channels"] if c["name"].casefold() == "alerta"), None)
                if alert and not state["sender"]["enabled"]:
                    state["sender"]["channel"] = alert["index"]
                for n in iface.nodes.values(): on_node(n, iface)
                state.update(status="conectado", error="")
            while iface.isConnected: time.sleep(1)
            raise ConnectionError("Rádio desconectado")
        except Exception as exc:
            with lock: state.update(status="reconectando", error=str(exc))
            time.sleep(5)
        finally:
            with lock:
                if radio is iface: radio = None
                state["channels"] = []
            if iface: iface.close()

def sender_loop():
    next_send = None
    while True:
        with lock:
            config = dict(state["sender"])
            iface = radio
        if not config["enabled"]:
            next_send = None
            time.sleep(0.3)
            continue
        if iface is None:
            time.sleep(1)
            continue
        if next_send is None: next_send = time.monotonic()
        if time.monotonic() < next_send:
            time.sleep(0.3)
            continue
        message = config["message"]
        if config["timestamp"]:
            message += " " + datetime.now().astimezone().isoformat(timespec="seconds")
        try:
            destination = config["destination"]
            with send_lock:
                iface.sendText(message, destinationId=destination, wantAck=destination != "^all", channelIndex=config["channel"])
            with lock:
                state["sender"].update(sent=state["sender"]["sent"] + 1, lastSent=time.time(), lastError="")
        except Exception as exc:
            with lock: state["sender"]["lastError"] = str(exc)
        next_send = time.monotonic() + config["interval"]

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path not in ("/api/sender", "/api/chat"):
            self.send_error(404); return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > 4096: raise ValueError("Tamanho inválido")
            request = json.loads(self.rfile.read(length))
            if self.path == "/api/chat":
                destination = request["destination"]
                message = request["message"]
                channel = request["channel"]
                if not isinstance(destination, str) or destination not in state["nodes"]: raise ValueError("Selecione um nó conhecido")
                if not isinstance(message, str) or not message.strip() or len(message.encode("utf-8")) > 200: raise ValueError("Mensagem deve ter entre 1 e 200 bytes")
                if isinstance(channel, bool) or not isinstance(channel, int) or channel not in [c["index"] for c in state["channels"]]: raise ValueError("Selecione um canal ativo")
                with lock: iface = radio
                if iface is None: raise ValueError("Rádio desconectado")
                with send_lock:
                    packet = iface.sendText(message, destinationId=destination, wantAck=True, channelIndex=channel)
                entry = {"time": time.time(), "direction": "sent", "peer": destination, "text": message, "packetId": packet_id(packet), "channel": channel}
                save_chat(entry)
                body, code = json.dumps(entry).encode(), 200
            else:
                body, code = self.configure_sender(request)
        except (ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
            body, code = json.dumps({"error": str(exc)}).encode(), 400
        except Exception as exc:
            body, code = json.dumps({"error": str(exc)}).encode(), 500
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def configure_sender(self, request):
            enabled = request["enabled"]
            message = request["message"]
            interval = request["interval"]
            timestamp = request["timestamp"]
            channel = request["channel"]
            destination = request["destination"]
            if not isinstance(enabled, bool) or not isinstance(timestamp, bool): raise ValueError("Opção inválida")
            if not isinstance(message, str) or not message.strip() or len(message.encode("utf-8")) > 180: raise ValueError("Mensagem deve ter entre 1 e 180 bytes")
            if isinstance(interval, bool) or not isinstance(interval, int) or not 30 <= interval <= 86400: raise ValueError("Intervalo deve ser de 30 a 86400 segundos")
            if enabled and (isinstance(channel, bool) or not isinstance(channel, int) or not 0 <= channel <= 7): raise ValueError("Selecione um índice de canal entre 0 e 7")
            if enabled and state["channels"] and channel not in [c["index"] for c in state["channels"]]: raise ValueError("Este canal está desativado no rádio")
            if not isinstance(destination, str) or (destination != "^all" and destination not in state["nodes"]): raise ValueError("Selecione um nó conhecido pelo rádio")
            with lock:
                state["sender"].update(enabled=enabled, message=message, interval=interval, timestamp=timestamp, channel=channel, destination=destination, lastError="")
                body = json.dumps(state["sender"]).encode()
            return body, 200
    def do_GET(self):
        if self.path == "/":
            body, mime = Path(__file__).with_name("monitor_nos.html").read_bytes(), "text/html; charset=utf-8"
        elif self.path == "/api/state":
            with lock: body = json.dumps({**state, "packets": list(state["packets"]), "chat": list(state["chat"])}, ensure_ascii=False).encode()
            mime = "application/json; charset=utf-8"
        elif self.path == "/app.js":
            body, mime = Path(__file__).with_name("monitor_nos_app.js").read_bytes(), "text/javascript; charset=utf-8"
        else:
            self.send_error(404); return
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--device", help="Porta serial, ex.: /dev/serial/by-id/...")
    parser.add_argument("--port", type=int, default=8766)
    parser.add_argument("--db", default=str(Path(__file__).with_name("monitor_nos.sqlite3")))
    args = parser.parse_args()
    init_db(args.db)
    threading.Thread(target=radio_loop, args=(args.device,), daemon=True).start()
    threading.Thread(target=sender_loop, daemon=True).start()
    print(f"http://127.0.0.1:{args.port}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", args.port), Handler).serve_forever()
