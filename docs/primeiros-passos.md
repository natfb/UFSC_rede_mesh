# Primeiros passos com Meshtastic

O Meshtastic permite trocar mensagens e dados entre rádios LoRa. Para conversar entre placas dentro do alcance, não precisa de Internet. O celular se conecta a uma placa para enviar mensagens e ver o que ela recebe.

## O que precisa

- Duas placas compatíveis com Meshtastic, para testar envio e recebimento.
- Antenas compatíveis com a frequência das placas, conectadas antes de transmitir.
- Cabo USB de dados e uma fonte de alimentação.
- Aplicativo, CLI ou cliente web para configurar os nós.

Comece com as placas próximas, antes de tentar aumentar a distância. [Guia inicial](https://meshtastic.org/docs/getting-started/).

## Configuração inicial

Depois de [gravar o firmware](firmware.md), conecte a primeira placa ao cliente escolhido e confira sua identificação. Configure o nome, a região e o preset. Repita na segunda placa.

Nos testes, foi utilizada a região `BR_902`. A referência por país do Meshtastic indica esse código para o Brasil; confira também se a placa e a antena correspondem à faixa utilizada. [Regiões por país](https://meshtastic.org/docs/configuration/region-by-country/).

Para os nós conversarem, confira região, preset e frequência/slot. Nos canais usados para mensagens, confira também nome e chave. Importar a configuração de canal por QR code ou URL ajuda a evitar diferenças entre as placas. [Configuração LoRa](https://meshtastic.org/docs/configuration/radio/lora/) e [canais](https://meshtastic.org/docs/configuration/radio/channels/).

## Enviar a primeira mensagem

1. Conecte o aplicativo à placa receptora e espere a conexão terminar.
2. Na outra placa, envie um texto novo, por exemplo `Teste LoRa 001`.
3. Confira se o texto apareceu no destino. Anote em qual placa e em qual cliente ele apareceu.
4. Repita no sentido contrário.

Para testar somente LoRa, deixe MQTT desabilitado durante o ensaio. Placas próximas com MQTT ativo podem ter mais de um caminho disponível.

## Papéis dos nós

As placas podem permanecer em **`CLIENT`**: esse papel já repassa mensagens de outros nós quando necessário. Portanto, uma placa intermediária também pode usar `CLIENT`, sem mudar para `ROUTER`. A retransmissão depende das regras de encaminhamento, da configuração de retransmissão e dos saltos disponíveis no pacote.

A tabela resume os papéis apresentados na documentação oficial:

| Papel | Função |
| --- | --- |
| `CLIENT` | Comunicação geral, com retransmissão quando outro nó ainda não retransmitiu. |
| `CLIENT_MUTE` | Participa da rede sem encaminhar pacotes alheios. |
| `CLIENT_HIDDEN` | Reduz anúncios e retransmite apenas tráfego local. |
| `CLIENT_BASE` | Base pessoal que favorece pacotes de ou para nós favoritos; trata os demais como `CLIENT`. |
| `TRACKER` | Prioriza posição GPS. |
| `LOST_AND_FOUND` | Anuncia localização periodicamente para recuperação do dispositivo. |
| `SENSOR` | Prioriza telemetria. |
| `TAK` | Comunicação integrada ao ATAK, com menos anúncios rotineiros. |
| `TAK_TRACKER` | Atualizações automáticas de posição para TAK. |
| `ROUTER` | Infraestrutura com retransmissão prioritária; aparece na lista de nós. |
| `ROUTER_LATE` | Infraestrutura que retransmite depois dos demais papéis. |
| `REPEATER` | Retransmissor sem presença na lista de nós; descontinuado desde o firmware 2.7.11. |

Use `CLIENT` nos testes iniciais. Reserve os papéis de infraestrutura para posições planejadas de cobertura. `ROUTER_CLIENT` foi descontinuado na versão 2.3.15. A disponibilidade dos papéis depende do firmware.

Fonte: [Meshtastic — papéis e comparação dos dispositivos](https://meshtastic.org/docs/configuration/radio/device/#roles).
