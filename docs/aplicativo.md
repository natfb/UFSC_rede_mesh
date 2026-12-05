# Como usar o aplicativo no celular

Os testes registrados foram feitos no Android; em uma das sessões foi usada a versão 2.8.3. Os nomes dos menus podem mudar entre versões.

## Conectar à placa

1. Instale o aplicativo pelos links da [página oficial](https://meshtastic.org/docs/software/android/).
2. Ligue a placa e ative o Bluetooth no celular.
3. No aplicativo, abra a seleção de conexão e escolha o dispositivo.
4. Se for solicitado um PIN, use o configurado na placa ou mostrado no display.
5. Aguarde a conexão e confira o nome e o ID do nó.

No projeto, `nh01` e `n003` são placas diferentes. Confira o ID, principalmente se o nome tiver sido alterado. [Conexões no Android](https://meshtastic.org/docs/software/android/user/connections/).

![Seleção de conexão por rede no aplicativo](imagens/Photos-1-001/Screenshot_20261204_144908_Meshtastic.jpg)

*Tela de seleção de conexão por rede, com nh01 e nl01 entre os dispositivos recentes. A captura está sem dispositivo selecionado; não comprova conexão ativa.*


## Configurar o rádio e os canais

Abra as configurações LoRa, selecione a região e confira o preset usado pelos outros nós. Salve e espere a reconexão, caso a placa reinicie. [Configuração inicial](https://meshtastic.org/docs/getting-started/initial-config/).

Na área de canais, importe a configuração compartilhada pelo grupo por QR code ou URL. Não publique um QR code que contenha a chave privada do canal.

> **Print 2 — configurações LoRa**  
> Espaço para região e preset.

> **Print 3 — canais**  
> Espaço para a lista de canais, sem mostrar chaves ou QR codes privados.

## Enviar e receber mensagens

Escolha a conversa do canal, escreva um texto novo e envie. Para mensagem direta, selecione o nó de destino. Observe o estado da mensagem e confira o recebimento no outro aparelho. Mensagens de canal usam a chave compartilhada; mensagens diretas podem depender das chaves públicas dos nós. [Mensagens e canais](https://meshtastic.org/docs/software/android/user/messages-and-channels/).

![Conversa direta com nl01](imagens/Photos-1-001/Screenshot_20261202_132615_Meshtastic.jpg)

*Conversa direta com nl01: a mensagem “da alice” aparece como entregue, enquanto outras tentativas têm estados diferentes. Esta captura é de mensagem direta, não de conversa de canal.*


![Detalhes de entrega e ACK](imagens/Photos-1-001/Screenshot_20261202_132607_Meshtastic.jpg)

*Detalhes de uma mensagem marcada como entregue: o aplicativo informa ACK retransmitido por n003.*


## O que aconteceu nos nossos testes

“Já ocorreu de a mensagem ser mostrada no display do Heltec mas não no meu celular conectado por Bluetooth.” Essa observação motivou testes separados de recepção na placa e apresentação no aplicativo.

Depois, textos chegaram ao app com Range Test ativo e `VERY_LONG_SLOW`. Também houve envio por TCP com espera que apareceu no celular. Esses resultados não fecham uma causa única para as falhas anteriores. A indicação `#invalid` no display continuou como investigação separada.

O ícone de nuvem coincidiu com o ensaio MQTT-only. Para identificar a rota com mais certeza, usamos também os metadados e o ID do pacote. Veja [os resultados](experimentos/mqtt-e-aplicativo.md).

## Localização

O Heltec V3 usado no projeto não tem GPS integrado. O Meshtastic permite usar posição fornecida pelo celular; é preciso habilitar o compartilhamento no cliente e dar as permissões necessárias. Ainda não validamos esse funcionamento na nossa montagem. Até lá, registre os pontos de teste manualmente. [Configuração de posição](https://meshtastic.org/docs/configuration/radio/position/).

### Fornecer a localização do celular para a mesh

Em **Configurações → Aplicação**, o aplicativo apresenta a opção **Fornecer localização para mesh**. Para usar a posição do celular, ative essa opção, permita o acesso à localização no Android e mantenha o aplicativo conectado à placa. Depois confira a atualização da posição no nó de destino.

![Configuração Fornecer localização para mesh no Android](imagens/Screenshot_20261204_153230_Meshtastic.jpg)

*Opção de compartilhamento da localização do celular. Na captura de 04/12/2026, o controle está desligado. A imagem documenta o caminho da configuração, mas não uma posição compartilhada com sucesso.*

### Posição apresentada na lista de nós

![Posição e telemetria do nl01 na lista de nós](imagens/Photos-1-001/Screenshot_20261202_133326_Meshtastic.jpg)

*O nl01 aparece com distância de 1,8 km e altitude de 16 m MSL. A captura comprova a exibição desses dados, mas não identifica a origem da posição nem valida o GPS do celular no Heltec.*

As fotos do LilyGO e a análise das capturas estão em [evidências dos experimentos de dezembro](experimentos/evidencias-dezembro.md).
