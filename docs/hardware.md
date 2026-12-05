# Hardware, antenas e sensores

## Placas

| Hardware | Quantidade nas anotações | Observações |
| --- | --- | --- |
| Heltec WiFi LoRa 32 V3 | 3 | ESP32-S3, rádio SX1262 e display OLED; sem GPS integrado |
| LilyGO T-Beam V1.1 | 2 rótulos registrados | `nl01` e `nl02`; `nl02` anotado como sem display. Conferir revisão e montagem de cada unidade |

Referências: [Heltec LoRa 32](https://meshtastic.org/docs/hardware/devices/heltec-automation/lora32/) e [T-Beam](https://wiki.lilygo.cc/products/t-beam-series/t-beam/).

## Identificação dos nós

Os nomes mudaram durante os testes. A tabela abaixo usa as leituras mais recentes registradas, de 02/12/2026.

| Nome | ID | Hardware |
| --- | --- | --- |
| `n003` | `!faa01a30` | Heltec V3 |
| `nh01` | `!faa06b3c` | Heltec V3 |
| `nl01` | `!dadfd334` | T-Beam V1.1 |
| `nh02` | `!fa6f1568` | Heltec V3, identificado no ensaio de 04/11/2026 como intermediário |
| `nh03` | A conferir | Rótulo antigo, anotado como verde; conferir correspondência com `n003` |
| `nl02` | A conferir | T-Beam anotado como sem display |

As marcações antigas também citavam `nh01` vermelho. Não somar `n003` como uma quarta Heltec sem conferir a placa física. Portas como `/dev/ttyUSB0` podem mudar e não identificam um nó sozinhas.

## Antenas

| Quantidade | Descrição registrada | Referência |
| --- | --- | --- |
| 3 | Pequenas, aproximadamente 47 × 8 mm, anunciadas para 868/915 MHz e 5 dBi | [Kit Heltec](https://www.usinainfo.com.br/esp32/heltec-esp32-v3-lora-wifi-32-sx1262-868915mhz-com-display-oled-com-usb-c-e-cp2102-8437.html) |
| 1 | Dobrável SMA, aproximadamente 11 cm, anunciada para 915 MHz | [Anúncio registrado](https://www.mercadolivre.com.br/antena-wifi-915mhz-sma-rf-lora-antena-dobravel-iot/up/MLBU5204041615) |
| 1 | Aproximadamente 20 cm, cabo de 1 m, anunciada para 868–915 MHz e 6 dBi | [Anúncio registrado](https://www.autocorerobotica.com.br/antena-lora-868-915mhz-6dbi-1m) |

Essas são as especificações anotadas dos anúncios. O ganho não foi medido e ainda não há comparação controlada de alcance entre as antenas.

## Display do T-Beam V1.1

Ligação anotada no projeto:

| Display | T-Beam |
| --- | --- |
| VCC | 3V3 |
| GND | GND |
| SCL | GPIO 22 |
| SDA | GPIO 21 |

Confira a revisão no [pinout da LILYGO](https://wiki.lilygo.cc/products/t-beam-series/t-beam/#pin-diagram) antes de montar.

## Sensores

| Sensor | Interface | Situação nos registros |
| --- | --- | --- |
| MQ-2 | Saída digital/GPIO | Alerta recebido em outros nós no ensaio registrado |
| HTU21D | I²C | Tentativa com falha; temperatura e umidade zeradas |
| BME280 | I²C | Previsto na proposta; fotos mostram módulo ambiental com temperatura e pressão no display, mas o modelo exato ainda precisa ser confirmado |

As tarefas antigas dizem “sensores I²C funcionaram e o módulo de telemetria também”. As fotos de 25/11/2026 agora documentam um módulo sensor na protoboard e dados ambientais no display do LilyGO. O componente exato continua sem identificação confirmada; esse resultado não deve ser atribuído automaticamente ao HTU21D ou ao BME280.

Sensores I²C suportados podem ser detectados na inicialização; a emissão dos dados ambientais depende do módulo de telemetria habilitado. Confira a lista correspondente ao firmware. [Telemetria e sensores suportados](https://meshtastic.org/docs/configuration/module/telemetry/).

## Montagem fotografada

![LilyGO com sensor e display na protoboard e antena externa](imagens/20261125_222443.jpg)

*Montagem do LilyGO com protoboard, sensor, display e antena externa com cabo. Foto de 25/11/2026. As leituras e a configuração do módulo estão descritas em [telemetria](telemetria.md).*

![Heltec nh02 em case com antena](imagens/20261125_222604.jpg)

*Heltec nh02 em case com antena conectada. O display mostra a identificação nh02, a região BR_902 e a versão 2.7.26. Foto de 25/11/2026. Esta é outra placa, distinta do LilyGO das fotos anteriores.*
