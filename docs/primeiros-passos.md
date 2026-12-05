# Primeiros passos com Meshtastic

O Meshtastic permite trocar mensagens e dados entre rádios LoRa. Para conversar entre placas dentro do alcance, não precisa de Internet. O celular se conecta a uma placa para enviar mensagens e ver o que ela recebe. MQTT entra quando queremos encaminhar pacotes por uma rede IP.

## O que precisa

- Duas placas compatíveis com Meshtastic, para testar envio e recebimento.
- Antenas compatíveis com a frequência das placas, conectadas antes de transmitir.
- Cabo USB de dados e uma fonte de alimentação.
- Aplicativo, CLI ou cliente web para configurar os nós.

Comece com as placas próximas, antes de tentar aumentar a distância. [Guia inicial](https://meshtastic.org/docs/getting-started/).

## Configuração inicial

Depois de [gravar o firmware](firmware.md), conecte a primeira placa ao cliente escolhido e confira sua identificação. Configure o nome, a região e o preset. Repita na segunda placa.

Nos registros do projeto foi usada a região `BR_902`. A referência por país do Meshtastic indica esse código para o Brasil; confira também se a placa e a antena correspondem à faixa utilizada. [Regiões por país](https://meshtastic.org/docs/configuration/region-by-country/).

Para os nós conversarem, confira região, preset e frequência/slot. Nos canais usados para mensagens, confira também nome e chave. Importar a configuração de canal por QR code ou URL ajuda a evitar diferenças entre as placas. [Configuração LoRa](https://meshtastic.org/docs/configuration/radio/lora/) e [canais](https://meshtastic.org/docs/configuration/radio/channels/).

## Enviar a primeira mensagem

1. Conecte o aplicativo à placa receptora e espere a conexão terminar.
2. Na outra placa, envie um texto novo, por exemplo `Teste LoRa 001`.
3. Confira se o texto apareceu no destino. Anote em qual placa e em qual cliente ele apareceu.
4. Repita no sentido contrário.

Para testar somente LoRa, deixe MQTT desabilitado durante o ensaio. Placas próximas com MQTT ativo podem ter mais de um caminho disponível.

## Papéis dos nós

Use `CLIENT` como ponto de partida. Um nó intermediário não precisa ser `ROUTER` só porque vai retransmitir mensagens. Os papéis de infraestrutura exigem planejamento de posição e cobertura. [Papéis dos dispositivos](https://meshtastic.org/docs/configuration/radio/device/).

## Como saber se os outros nós receberam os dados

Nos testes, separamos quatro acontecimentos: o envio foi solicitado, o broker recebeu uma publicação, a placa de destino recebeu o pacote e o aplicativo mostrou o texto. Registre cada um separadamente. Um contador de envios ou um ACK não comprova que alguém leu a mensagem no celular. Veja os [experimentos](experimentos/README.md).
