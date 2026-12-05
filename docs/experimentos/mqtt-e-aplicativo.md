# Testes de MQTT e apresentação no aplicativo

Base: sessão iniciada em 30/10/2026. Foram usadas duas Heltec V3: A/n003 (`!faa01a30`) e B/nh01 (`!faa06b3c`), com firmware `2.7.26.54e0d8d`. O canal secundário era “Alerta”.

## Broker local

O Mosquitto estava no computador `192.168.3.60`. As placas se conectaram à LAN como `192.168.3.53` e `192.168.3.54`. Esses endereços pertencem à sessão e podem mudar.

Primeiro foi confirmado uplink de cada placa pelo tópico próprio no broker. Depois foram recebidas mensagens nos dois sentidos com `via_mqtt=true`. Como as placas estavam próximas, esse primeiro resultado ainda permitia tráfego por LoRa.

### Isolar MQTT

Foi desabilitado `lora.tx_enabled` nas duas placas e a leitura confirmou `false`. MQTT continuou ativo.

| Pacote | Destino | Evidência |
| --- | --- | --- |
| `E5B-MQTT-A-001` | B | ID `643823503`, `TRANSPORT_MQTT`, `via_mqtt=true`, sem RSSI |
| `E5B-MQTT-B-001` | A | ID `91305482`, mesmos indicadores |

Isso confirmou comunicação MQTT nos dois sentidos com TX LoRa bloqueado. A amostra foi de um pacote por direção.

### Controle negativo e recuperação

Com TX LoRa ainda bloqueado, MQTT foi desligado em B. A publicou `E5B-NEG-A-001`; o broker registrou a publicação e B não registrou a mensagem durante 35 segundos.

MQTT foi reativado em B. O novo pacote `E5B-REC-A-001`, ID `1413541069`, chegou com `TRANSPORT_MQTT`. Ao terminar, TX LoRa e MQTT foram relidos como ativos nas duas placas. O controle teve um pacote por condição.

### LoRa até o gateway, depois MQTT

Com MQTT desligado em A, B recebeu `E5B-RF-UP-A-001` por LoRa: ID `268639849`, `TRANSPORT_LORA`, RSSI de `-26 dBm`. No broker apareceu um envelope com o mesmo ID e origem, publicado pelo gateway B.

Esse pacote documentou A → LoRa → B → MQTT. Não houve comprovação, nesse ensaio, de uma terceira placa recebendo a publicação.

## Broker público e hotspot

Na sessão registrada como 30/10/2026, nh01 usou o hotspot do celular e n003 permaneceu na LAN. Ambas apontaram para `broker.hivemq.com`, com root comum e payload cifrado, sem TLS.

Com TX LoRa da nh01 desligado e confirmado, `MQTT-ONLY-20261030` chegou ao n003 com `via_mqtt=true` e `TRANSPORT_MQTT`. O pacote comprovou nh01 → hotspot → HiveMQ → LAN → n003 sem transmissão LoRa da origem.

TX LoRa foi restaurado. Falta testar o sentido inverso e o controle negativo nesse broker. A comunicação bidirecional comprovada anteriormente usou o broker local.

## Mensagens no aplicativo

A dúvida inicial era: “já ocorreu de a mensagem ser mostrada no display do Heltec mas não no meu celular conectado por Bluetooth”.

O pacote `E5B-APP-RF-002`, ID `1130550056`, foi registrado pela nh01 como `TRANSPORT_LORA`, com RSSI `-23 dBm`. O usuário confirmou o texto no display, mas não no app conectado à placa.

Nos testes seguintes:

- Textos enviados por USB apareceram no aplicativo com `VERY_LONG_SLOW` e Range Test pausado.
- Depois de restaurar Range Test para 60 s, outro texto enviado por USB também apareceu.
- Um texto enviado por TCP com `--wait-to-disconnect 5` apareceu no app.
- Um texto do ensaio MQTT-only apareceu com ícone de nuvem no Android 2.8.3.

Esses resultados mostram que Range Test ativo e VLS não impediam necessariamente as mensagens. Instabilidade ou encerramento da sessão TCP permaneceu como possível fator, sem causa única comprovada. `#invalid` no display continuou como problema separado.

## Referências do método

- [MQTT: Wi-Fi direto, proxy e flags dos canais](https://meshtastic.org/docs/configuration/module/mqtt/)
- [Bloqueio de transmissão LoRa](https://meshtastic.org/docs/configuration/radio/lora/#transmit-enabled)
- [Mensagens no Android](https://meshtastic.org/docs/software/android/user/messages-and-channels/)
- [Relato de inconsistência no ícone MQTT](https://github.com/meshtastic/Meshtastic-Android/issues/3434)

Os ícones foram observações auxiliares. As conclusões de rota usaram condições controladas e metadados por pacote.
