# Rede Meshtastic

> Projeto de Sistemas Ubíquos e Embarcados — UFSC<br>
> **Estudante:** Natalia Farias Bianchini<br>
> **Professor:** Jim Lau

## Descrição

O projeto utiliza rádios LoRa com firmware Meshtastic para comunicação e monitoramento. A montagem reúne placas Heltec V3 e LilyGO T-Beam. Pelo celular ou computador, é possível enviar mensagens, consultar a posição dos nós e acompanhar as leituras de um sensor conectado ao T-Beam.

## Motivação

Em locais sem acesso à internet ou à rede celular, a troca de mensagens e o monitoramento de sensores precisam de uma alternativa de comunicação. O projeto explora o uso de LoRa e Meshtastic para transmitir mensagens, leituras ambientais e alertas entre placas, com retransmissão por nós intermediários. Quando há acesso à internet, a integração via MQTT permite conectar nós em redes diferentes.

## Objetivos

- Testar a troca de mensagens por rádio e o encaminhamento de pacotes entre redes por MQTT.
- Integrar sensores à rede para transmitir leituras ambientais e alertas de gás.
- Investigar o alcance da comunicação e a participação de nós intermediários.

## Arquitetura da rede

![T-Beam com sensores e duas Heltec conectadas por LoRa, com caminhos via Wi-Fi até o broker MQTT](docs/imagens/mesh_lora%20%282%29.png)

As setas horizontais representam os enlaces LoRa entre as placas. Nesse caminho, os rádios podem trocar mensagens mesmo sem acesso à internet. As linhas azuis mostram o segundo caminho usado no projeto. Uma placa conectada ao Wi-Fi publica o pacote no broker MQTT, que o distribui aos nós inscritos no tópico.

## Hardware e software

| Componente | Uso no projeto |
| --- | --- |
| LilyGO T-Beam V1.1 | Conexão dos sensores e exibição das leituras no display. |
| Heltec WiFi LoRa 32 V3 | Envio, recepção e testes com um nó intermediário. |
| Sensor ambiental I²C e sensor de gás MQ-2 | Leitura de temperatura e pressão no barramento I²C e detecção de acionamento pela saída digital do MQ-2. |
| Meshtastic | Firmware dos rádios, aplicativo Android, cliente web e CLI para configuração e troca de mensagens. |
| Mosquitto e HiveMQ | Brokers utilizados nos testes de MQTT em rede local e pela internet. |

As placas e os modelos de antena estão no [inventário de hardware](docs/hardware.md). O [esquema de ligação do T-Beam](docs/sensores.md#esquema-de-ligação-do-t-beam) mostra o sensor e o display na protoboard.

## Configuração das placas

1. **Separe o material:** duas [placas com antena](docs/hardware.md) e um cabo USB de dados.

2. **Prepare as placas:** conecte a antena antes de ligar cada placa. Depois, [grave o firmware Meshtastic](docs/firmware.md).

3. **Configure a comunicação:** use a mesma região, o mesmo preset LoRa e o mesmo canal nas duas placas. Faça a configuração pelo [aplicativo Android](docs/aplicativo.md), pelo [cliente web](docs/cliente-web.md) ou pela [CLI no Ubuntu](docs/cli.md).

4. **Teste a troca de mensagens:** com as placas próximas, [envie uma mensagem pelo canal](docs/primeiros-passos.md#enviar-a-primeira-mensagem). Confira se o texto apareceu na outra placa e envie uma resposta.

5. **Reproduza o teste com um broker, se desejado:** siga a [configuração de Wi-Fi e MQTT](docs/mqtt.md).

6. **Acompanhe os pacotes pelo computador, se desejado:** utilize o [monitor local de nós](docs/monitor.md).

## Resultados dos testes

| Experimento | Resultado observado |
| --- | --- |
| [Comunicação por MQTT](docs/experimentos/mqtt-e-aplicativo.md) | Duas Heltec trocaram mensagens nos dois sentidos com a transmissão LoRa desligada. |
| [Telemetria no T-Beam](docs/sensores.md#resultados-dos-testes) | O display apresentou 27,0 °C e 1018 hPa. |
| [Alerta de gás com o MQ-2](docs/sensores.md#mq-2-no-lilygo-t-beam) | Cada acionamento gerou um pacote. Outros nós no mesmo canal receberam o texto do alerta. |
| [Retransmissão de pacotes](docs/experimentos/retransmissao.md) | n003 aparece como intermediário na rota e na retransmissão do ACK. |
| [Teste de alcance](docs/experimentos/alcance.md) | Uma mensagem manual chegou por LoRa. |

O [índice dos experimentos](docs/experimentos/README.md) reúne os testes de MQTT, retransmissão, alcance e sensores.

## Estrutura do projeto

```text
README.md                  Apresentação do projeto e roteiro de configuração
code/
└── monitor_nos/           Painel Python, interface React e dependências
docs/
├── primeiros-passos.md    Configuração inicial e primeiro teste por rádio
├── firmware.md            Gravação do firmware
├── aplicativo.md          Tutorial para Android
├── cliente-web.md         Tutorial para o navegador
├── cli.md                 Comandos no Ubuntu
├── hardware.md            Placas, antenas e identificação dos nós
├── sensores.md            Ligação, telemetria e testes com sensores
├── mqtt.md                Configuração das placas e do broker
├── monitor.md             Uso do painel local
├── experimentos/          Procedimentos, resultados e limitações dos testes
└── imagens/               Diagramas, fotos e telas dos tutoriais
```
