# Experimentos e resultados

Esta seção apresenta os experimentos realizados, os resultados observados e os testes pendentes.

| Experimento | Resultado registrado | O que falta |
| --- | --- | --- |
| [MQTT local](mqtt-e-aplicativo.md) | Uplink de duas Heltec; entrega nos dois sentidos com TX LoRa bloqueado; controle negativo e recuperação | Mais amostras por condição |
| [HiveMQ e hotspot](mqtt-e-aplicativo.md#broker-público-e-hotspot) | Um pacote entregue do hotspot à LAN, com TX LoRa da origem bloqueado | Sentido inverso e controle negativo no broker público |
| [Aplicativo e display](mqtt-e-aplicativo.md#mensagens-no-aplicativo) | Recepção LoRa na placa sem texto no app em uma ocorrência; textos posteriores apareceram | Causa das falhas anteriores e `#invalid` |
| [Retransmissão de pacotes](retransmissao.md) | n003 identificado na rota entre nh01 e nl01 e na retransmissão do ACK | Medir a taxa de entrega |
| [Range Test e alcance](alcance.md) | Mensagem manual por LoRa; módulo ausente no firmware do T-Beam usado | Teste quantitativo de distância e entrega |
| [MQ-2 e HTU21D](../sensores.md#resultados-dos-testes) | Alerta digital MQ-2 recebido; HTU21D com falha; montagem ambiental fotografada com temperatura e pressão | Identificar o módulo ambiental e correlacionar leituras locais e remotas |

## Evidências fotográficas

As [evidências de retransmissão de pacotes](retransmissao.md) mostram n003 como intermediário na rota entre nh01 e nl01 e na retransmissão do ACK. As imagens também mostram as mensagens enviadas pelo aplicativo no display do LilyGO.

## O que registrar em cada teste

Anote data, placas e IDs, firmware, versão do cliente, antenas, alimentação, região, preset, canais sem as chaves, local, distância e obstáculos. Para cada mensagem, registre texto ou sequência, ID do pacote, horário, destino, recepção, ACK e metadados disponíveis.

Para calcular taxa de entrega, defina antes a quantidade de mensagens e a janela de espera. Conte os IDs únicos recebidos no destino e divida pelo total enviado. Separe os resultados por cenário. Os testes de um pacote mostram funcionamento naquela condição, mas não medem confiabilidade da rede.
