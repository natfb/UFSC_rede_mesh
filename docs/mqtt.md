# Wi-Fi e MQTT

MQTT foi usado para levar mensagens ao broker e ligar nós em redes diferentes. Foram testados Mosquitto local e HiveMQ público.

O [diagrama da rede](../README.md#arquitetura-da-rede) mostra os enlaces LoRa entre as placas e o caminho por Wi-Fi até o broker. Para reproduzir o teste em uma rede local, comece pelo Mosquitto.

## Broker local com Mosquitto

Exemplo para um ensaio em uma LAN de confiança, sem autenticação nem TLS. Não exponha esse listener à Internet.

```bash
mkdir -p mosquitto/config
```

Crie `mosquitto/config/mosquitto.conf`:

```text
listener 1883
allow_anonymous true
```

Na pasta que contém `mosquitto/`, execute:

```bash
docker run -d \
  --name mosquitto \
  -p 1883:1883 \
  -v "$PWD/mosquitto/config:/mosquitto/config:ro" \
  eclipse-mosquitto:2
```

Se já existir um contêiner com esse nome, confira o estado antes de tentar criar outro. Para testar o broker, abra um assinante:

```bash
docker exec -it mosquitto mosquitto_sub -h localhost -t "teste/topico" -v
```

Em outro terminal:

```bash
docker exec mosquitto mosquitto_pub -h localhost -t "teste/topico" -m "Ola via Docker!"
```

Esse teste verifica o broker, ainda sem envolver o Meshtastic. Referência: [imagem oficial do Eclipse Mosquitto](https://hub.docker.com/_/eclipse-mosquitto).

## Configurar as placas

Nos testes, a configuração de Wi-Fi e MQTT das placas foi feita pela [CLI no Ubuntu](cli.md), conforme os comandos abaixo. A mesma configuração também pode ser feita pelo [aplicativo Android](aplicativo.md) ou pelo [cliente web](cliente-web.md), preenchendo os campos equivalentes de rede, MQTT e uplink/downlink do canal.

Conecte cada placa ao Wi-Fi pelo cliente escolhido. Preencha SSID e senha localmente. Para broker no computador, use o IP dele na LAN, e não `localhost`.

Nos exemplos, configure `PORTA` como no [guia da CLI](cli.md). Substitua o IP pelo do seu broker:

```bash
meshtastic --port "$PORTA" --set mqtt.address "<IP>"
meshtastic --port "$PORTA" --set mqtt.root "ufsc-lab-teste"
meshtastic --port "$PORTA" --set mqtt.proxy_to_client_enabled false
meshtastic --port "$PORTA" --set mqtt.encryption_enabled true
meshtastic --port "$PORTA" --set mqtt.tls_enabled false
meshtastic --port "$PORTA" --set mqtt.enabled true
```

O exemplo usa Wi-Fi direto na placa e o listener local acima. No canal já criado para o teste — índice 1, “Alerta”, nos ensaios realizados:

```bash
meshtastic --port "$PORTA" --ch-index 1 --ch-set uplink_enabled true
meshtastic --port "$PORTA" --ch-index 1 --ch-set downlink_enabled true
```

Uplink permite publicar; downlink permite receber do broker. Configure as duas placas com o mesmo broker, root e canal compatível. Criptografia do payload e TLS são configurações diferentes. [Configuração MQTT do Meshtastic](https://meshtastic.org/docs/configuration/module/mqtt/).

## Verificar

```bash
docker exec -it mosquitto mosquitto_sub -h localhost -t "ufsc-lab-teste/#" -v
```

Envie um texto novo pelo canal configurado. Uma publicação no tópico comprova chegada ao broker. Para comprovar chegada à outra placa, confira o pacote no destino. O payload cifrado pode aparecer como dados binários.

Nos testes foi possível separar LoRa e MQTT bloqueando temporariamente TX LoRa. Isso foi um procedimento de ensaio, com restauração ao final. Veja [método e resultados](experimentos/mqtt-e-aplicativo.md).
