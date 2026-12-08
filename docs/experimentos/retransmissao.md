# Evidências de retransmissão de pacotes

As capturas mostram o nó **n003** como intermediário entre **nh01** e **nl01**, tanto no rastreamento da rota quanto na retransmissão da confirmação de entrega (ACK). As fotos do LilyGO complementam o teste ao mostrar mensagens no destino.

## Mensagens enviadas pelo aplicativo e recebidas no LilyGO

A conversa com nl01 contém mensagens com resultados diferentes. A mensagem “da alice” aparece como `Delivered to recipient`. Outras aparecem como `Relayed, not confirmed by recipient`, enquanto há tentativas com `Failed to deliver to mesh`.

Nos detalhes, `Delivered to recipient` indica entrega ao destinatário e `Ack relayed by Meshtastic n003 (0x30)` identifica n003 como retransmissor do ACK. Isso evidencia sua participação no retorno da confirmação, mas não significa que a mensagem foi lida por uma pessoa.

<img src="../imagens/Photos-1-001/Screenshot_20261202_132615_Meshtastic.jpg" alt="Conversa com nl01 e estados de envio" width="320">

*Figura 1 — Mensagens enviadas pelo aplicativo, com confirmação e tentativas sem confirmação. Captura de 02/12/2026.*

<img src="../imagens/Photos-1-001/Screenshot_20261202_132607_Meshtastic.jpg" alt="Detalhes da confirmação e ACK retransmitido pelo n003" width="320">

*Figura 2 — Detalhes de entrega apresentados pelo aplicativo. Captura de 02/12/2026.*

As mesmas mensagens enviadas pelo aplicativo aparecem no display do LilyGO nl01. A conversa mostra “do 3 piso ufs 13:23”, de 02/12/2026, e a foto de 03/12 mostra o texto na lista de mensagens diretas. A outra foto mostra “3 piso ufsc novamente” no canal “Alerta”.

Para a mensagem “do 3 piso ufs 13:23”, o aplicativo não indica confirmação do destinatário, embora o texto esteja visível no LilyGO. A recepção do texto e o retorno do ACK são observações distintas; as imagens não esclarecem a ausência dessa confirmação.

<img src="../imagens/Photos-1-001/Screenshot_20261203_164022_Meshtastic.jpg" alt="Histórico de mensagens enviadas ao nl01" width="320">

*Figura 3 — Conversa com nl01, incluindo mensagem do terceiro piso. Captura salva em 03/12/2026; o histórico mostra mensagens de 02/12/2026.*

![Mensagem direta do terceiro piso no display do LilyGO](../imagens/Photos-1-001%20%281%29/20261203_163142.jpg)

*Figura 4 — Texto “do 3 piso ufs 13:23” apresentado na lista de mensagens diretas do LilyGO. Foto de 03/12/2026.*

![Mensagem no canal Alerta exibida no LilyGO](../imagens/Photos-1-001%20%281%29/20261203_163126.jpg)

*Figura 5 — Texto “3 piso ufsc novamente” no canal “Alerta”, no display do LilyGO. Foto de 03/12/2026.*

## Rastreamento com nó intermediário

A captura da ferramenta “Traçar rota” apresenta **nh01 → n003 → nl01** na ida e **nl01 → n003 → nh01** na volta, com duração indicada de **7,0 s**. A interface também mostra valores em dB para cada trecho.

<img src="../imagens/Photos-1-001/Screenshot_20261202_133407_Meshtastic.jpg" alt="Rota nh01 n003 nl01 na ida e na volta" width="320">

*Figura 6 — Rastreamento exibido no aplicativo com passagem por n003.*

## Resultado

O aplicativo identificou **n003 como intermediário na rota e como retransmissor do ACK**. Essas são as evidências de retransmissão apresentadas. As fotos confirmam textos no display do destino, mas não permitem atribuir a mesma rota a cada mensagem fotografada.