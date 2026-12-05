# Mensagens diretas: Channel/key mismatch

Em 02/12/2026, o usuário relatou `Channel/key mismatch` ao enviar mensagem direta do nl01 para n003 e ausência de resposta ao pedido de NodeInfo.

Uma leitura USB identificou n003 como `!faa01a30`. O cadastro de nl01 (`!dadfd334`) existia, mas continha uma chave pública diferente da referência lida diretamente no nl01. Região `BR_902` e preset `VERY_LONG_SLOW` coincidiam.

O contato antigo foi preservado localmente e atualizado por `addContactURL` com a chave pública de referência. Nova conexão USB confirmou que a chave salva correspondia à do nl01. Não foram alteradas as chaves próprias dos dispositivos nem configuradas chaves de administração.

## Resultado e próximo teste

A correção do cadastro foi confirmada por releitura. Ainda falta enviar mensagens diretas novas nos dois sentidos, dentro do alcance, e verificar recepção e ACK. Não há entrega comprovada após essa correção nos registros consultados.

Para investigar novamente, confirme primeiro a identidade física dos nós e compare a chave do contato com a lida no próprio dispositivo. A chave de um contato não deve substituir a identidade do nó local nem ser colocada em Admin Key para tentar resolver mensagens.

Referências: [mensagens e troca de chaves](https://meshtastic.org/docs/software/android/user/messages-and-channels/), [criptografia e administração](https://meshtastic.org/docs/overview/encryption/) e [discussão sobre chaves antigas](https://github.com/meshtastic/firmware/discussions/6079).

## Evidência posterior acrescentada ao relatório

As [capturas de dezembro](evidencias-dezembro.md#mensagem-enviada-pelo-aplicativo-e-confirmação) incluem uma mensagem direta a nl01 marcada como entregue e um ACK retransmitido por n003. As fotos também mostram mensagens diretas no LilyGO. Isso complementa o registro anterior de ausência de teste posterior, mas não comprova, por si só, entrega direta nl01 ↔ n003 nos dois sentidos nem estabelece a relação temporal com a correção do contato.
