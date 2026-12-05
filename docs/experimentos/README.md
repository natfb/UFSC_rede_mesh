# Experimentos e resultados

Aqui ficam os testes que já foram feitos e o que ainda precisa ser repetido. Os resumos vieram dos registros locais anteriores; não foram feitos novos ensaios nas placas durante esta reorganização.

| Experimento | Resultado registrado | O que falta |
| --- | --- | --- |
| [MQTT local](mqtt-e-aplicativo.md) | Uplink de duas Heltec; entrega nos dois sentidos com TX LoRa bloqueado; controle negativo e recuperação | Mais amostras por condição |
| [Três Heltec](tres-nos.md) | Configurações comparadas, uplink de C e um pacote LoRa C → B | Uplink de B, isolamento completo e retransmissão pelo intermediário |
| [HiveMQ e hotspot](mqtt-e-aplicativo.md#broker-público-e-hotspot) | Um pacote entregue do hotspot à LAN, com TX LoRa da origem bloqueado | Sentido inverso e controle negativo no broker público |
| [Aplicativo e display](mqtt-e-aplicativo.md#mensagens-no-aplicativo) | Recepção LoRa na placa sem texto no app em uma ocorrência; textos posteriores apareceram | Causa das falhas anteriores e `#invalid` |
| [Range Test e alcance](alcance.md) | Mensagem manual por LoRa; módulo ausente no firmware do T-Beam usado | Teste quantitativo de distância e entrega |
| [MQ-2 e HTU21D](sensores.md) | Alerta digital MQ-2 recebido; HTU21D com falha; montagem ambiental fotografada com temperatura e pressão | Identificar o módulo ambiental e correlacionar leituras locais e remotas |
| [Chaves de mensagens diretas](chaves.md) | Contato do nl01 corrigido no n003 em 02/12/2026 | Mensagens novas nos dois sentidos e ACK |

## Evidências fotográficas

As [evidências de dezembro](evidencias-dezembro.md) mostram posição e telemetria do nl01, estados de entrega no aplicativo, rastreamento por n003 e textos recebidos no display do LilyGO. Elas complementam os testes anteriores e estão acompanhadas de legendas e análise.

## O que registrar em cada teste

Anote data, placas e IDs, firmware, versão do cliente, antenas, alimentação, região, preset, canais sem as chaves, local, distância e obstáculos. Para cada mensagem, registre texto ou sequência, ID do pacote, horário, destino, recepção, ACK e metadados disponíveis.

Para calcular taxa de entrega, defina antes a quantidade de mensagens e a janela de espera. Conte os IDs únicos recebidos no destino e divida pelo total enviado. Separe os resultados por cenário. Os testes de um pacote mostram funcionamento naquela condição, mas não medem confiabilidade da rede.
