# Evidências dos experimentos — dezembro de 2026

As capturas do aplicativo e as fotos do LilyGO complementam os registros dos testes. As datas abaixo seguem os nomes dos arquivos; quando a tela mostra outra data ou um histórico, essa diferença está indicada. As imagens documentam o que foi apresentado nas interfaces, sem acrescentar medições que não foram registradas.

## Posição e telemetria do nl01

Na captura de 02/12/2026, o aplicativo conectado à nh01 mostra o T-Beam nl01 (`!dadfd334`) com distância de **1,8 km**, altitude de **16 m MSL**, temperatura de **29,2 °C** e pressão de **1.004,7 hPa**. O cadastro aparece com atualização de 52 minutos antes da captura.

Isso registra que havia informação de posição e telemetria disponível no aplicativo. A distância é a calculada e exibida pela interface; não é uma medição de alcance direto do rádio. A tela também não identifica a origem da posição, portanto ainda não confirma o compartilhamento de GPS do celular para um Heltec, nem qual sensor produziu as leituras ambientais.

<img src="../imagens/Photos-1-001/Screenshot_20261202_133326_Meshtastic.jpg" alt="Lista de nós com posição e telemetria do nl01" width="320">

*Figura 1 — Posição e dados ambientais do nl01 apresentados no aplicativo. Captura de 02/12/2026.*

## Mensagem enviada pelo aplicativo e confirmação

A conversa com nl01 contém mensagens com resultados diferentes. A mensagem “da alice” aparece como `Delivered to recipient`. Outras aparecem como `Relayed, not confirmed by recipient`, enquanto há tentativas com `Failed to deliver to mesh`.

A janela de detalhes de entrega mostra `Delivered to recipient`, `Heard 2 relays` e `Ack relayed by Meshtastic n003 (0x30)`. É uma evidência de confirmação apresentada pelo aplicativo, incluindo a indicação de retransmissão do ACK por n003. Não se trata de confirmação de leitura por uma pessoa.

<img src="../imagens/Photos-1-001/Screenshot_20261202_132615_Meshtastic.jpg" alt="Conversa com nl01 e estados de envio" width="320">

*Figura 2 — Mensagens enviadas pelo aplicativo, com confirmação e tentativas sem confirmação. Captura de 02/12/2026.*

<img src="../imagens/Photos-1-001/Screenshot_20261202_132607_Meshtastic.jpg" alt="Detalhes da confirmação e ACK retransmitido pelo n003" width="320">

*Figura 3 — Detalhes de entrega apresentados pelo aplicativo. Captura de 02/12/2026.*

## Rastreamento com nó intermediário

A captura da ferramenta “Traçar rota” apresenta **nh01 → n003 → nl01** na ida e **nl01 → n003 → nh01** na volta, com duração indicada de **7,0 s**. A interface também mostra valores em dB para cada trecho.

Esse registro acrescenta evidência de um percurso relatado pelo aplicativo com n003 como intermediário. A captura foi salva em 02/12/2026, mas não permite determinar com segurança a data exata da consulta selecionada no histórico. O resultado não corresponde ao ensaio anterior com nh02 designado intermediário e não substitui uma série de testes com o intermediário ligado e desligado.

<img src="../imagens/Photos-1-001/Screenshot_20261202_133407_Meshtastic.jpg" alt="Rota nh01 n003 nl01 na ida e na volta" width="320">

*Figura 4 — Rastreamento exibido no aplicativo com passagem por n003.*

## Texto recebido no LilyGO

A captura salva em 03/12/2026 mostra a conversa com nl01 e o texto “do 3 piso ufs 13:23”, datado de 02/12/2026 na própria tela. As fotos de 03/12/2026 mostram esse texto no display do LilyGO, na lista de mensagens diretas. Outra foto mostra “3 piso ufsc novamente” no canal “Alerta”.

A coincidência do texto entre a conversa e o display é uma evidência visual de apresentação da mensagem no LilyGO. Para “do 3 piso ufs 13:23”, o aplicativo ainda mostra ausência de confirmação do destinatário, apesar de o texto estar visível na placa fotografada. Sem ID de pacote e horários correlacionados, as imagens não fecham o diagnóstico dessa diferença nem identificam se o transporte foi LoRa, MQTT ou uma combinação dos dois.

<img src="../imagens/Photos-1-001/Screenshot_20261203_164022_Meshtastic.jpg" alt="Histórico de mensagens enviadas ao nl01" width="320">

*Figura 5 — Conversa com nl01, incluindo mensagem do terceiro piso. Captura salva em 03/12/2026; o histórico mostra mensagens de 02/12/2026.*

![Mensagem direta do terceiro piso no display do LilyGO](../imagens/Photos-1-001%20%281%29/20261203_163142.jpg)

*Figura 6 — Texto “do 3 piso ufs 13:23” apresentado na lista de mensagens diretas do LilyGO. Foto de 03/12/2026.*

![Mensagem no canal Alerta exibida no LilyGO](../imagens/Photos-1-001%20%281%29/20261203_163126.jpg)

*Figura 7 — Texto “3 piso ufsc novamente” no canal “Alerta”, no display do LilyGO. Foto de 03/12/2026.*

## Resultado acrescentado pelas imagens

As evidências acrescentam posição e telemetria visíveis no aplicativo, uma mensagem marcada como entregue com detalhes do ACK, um rastreamento com intermediário e textos apresentados no LilyGO. Continuam em aberto a origem da posição, o caminho de cada mensagem fotografada e a taxa de entrega. A distância de 1,8 km exibida no cadastro não foi adotada como alcance direto validado.
