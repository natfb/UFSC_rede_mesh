# Como usar o aplicativo no celular

Este tutorial apresenta a conexão e o uso do Meshtastic no Android. Nos testes, foi utilizada a versão 2.8.3; os nomes dos menus podem variar entre versões.

## 1. Instalar o aplicativo e preparar a placa

1. Instale o Meshtastic pelos links da [página oficial para Android](https://meshtastic.org/docs/software/android/).
2. Com a placa desligada, conecte a antena. Só depois ligue a alimentação por USB ou bateria.
3. Ative o Bluetooth do celular e mantenha a placa próxima durante a configuração.
4. Abra o aplicativo e conceda as permissões solicitadas para localizar dispositivos próximos. Em versões antigas do Android, a busca por Bluetooth também pode exigir a localização ativada.

## 2. Conectar o celular à placa

1. Abra a área de conexão do aplicativo.
2. Selecione **Bluetooth** e inicie a busca por dispositivos.
3. Selecione a placa desejada na lista.

4. Quando o Android solicitar o pareamento, informe o PIN configurado na placa ou apresentado no display.
5. Aguarde o carregamento das informações e confira o nome e o ID do nó conectado.


### Alternativa: conectar pela rede Wi-Fi

Para essa conexão, a placa precisa estar com o Wi-Fi configurado e acessível na mesma rede do celular. A configuração de rede está descrita em [Wi-Fi e MQTT](mqtt.md).

1. Na área de conexão, selecione **Rede**.

   <img src="imagens/Photos-1-001/Screenshot_20261204_144908_Meshtastic.jpg" alt="Seleção de conexão por rede no aplicativo" width="320">

   *Seleção de conexão por rede, com nh01 e nl01 entre os dispositivos recentes.*

2. Selecione a placa descoberta.

## 3. Configurar o rádio

1. Com a placa conectada, abra **Configurações** e acesse a configuração de **LoRa** do dispositivo.

   <img src="imagens/Screenshot_20261208_104022_Meshtastic.jpg" alt="Menu de configurações com as opções LoRa e Canais" width="320">

   *Menu de configurações do nh01, mostrado sem conexão ativa com o rádio.*

2. Defina a região como **BR_902**, utilizada nos testes.
3. Selecione o mesmo preset nas placas que vão se comunicar. Nos experimentos, foi utilizado principalmente **VERY_LONG_SLOW**.
4. Confira se a frequência ou o slot também coincide entre as placas.

   <img src="imagens/Screenshot_20261208_104012_Meshtastic.jpg" alt="Tela LoRa com Brazil 902MHz e Very Long Range - Slow" width="320">

   *Região Brazil 902MHz e preset Very Long Range - Slow, com edição indisponível enquanto o rádio está desconectado.*

5. Salve as alterações. Se a placa reiniciar, aguarde a reconexão antes de continuar.
6. Repita a configuração nas demais placas.

## 4. Configurar o canal de mensagens

1. Na placa que já possui o canal desejado, abra **Configurações → Canais** e use a opção de compartilhamento por QR code ou URL.
2. No celular conectado à outra placa, abra o link compartilhado ou use a leitura do QR code do canal.
3. Confira a configuração apresentada e confirme a importação.
4. Verifique se o canal aparece na lista. O nome e a chave compartilhada devem coincidir nas placas participantes.

   <img src="imagens/Screenshot_20261208_104033_Meshtastic.jpg" alt="Lista de conversas com os canais VLongSlow e Alerta" width="320">

   *Canais VLongSlow e Alerta na lista de conversas, sem exposição das chaves.*

O QR code e a URL podem incluir a chave do canal; o compartilhamento deve ser feito apenas com os participantes da rede.

## 5. Enviar uma mensagem no canal

1. Conecte cada celular à sua respectiva placa e mantenha as placas próximas no primeiro teste.
2. Abra a lista de conversas e selecione o canal configurado.
3. Digite uma mensagem identificável, como `Teste LoRa 001`, e envie.
4. No outro celular, abra o mesmo canal e confira se o texto apareceu.

5. Envie uma resposta para testar o sentido contrário.

Para testar apenas a comunicação por LoRa, mantenha o MQTT desativado nas placas participantes.

## 6. Enviar uma mensagem direta

1. Abra a lista de nós e selecione o destinatário.
2. Abra a opção de mensagem direta.
3. Digite o texto e envie.

   <img src="imagens/Photos-1-001/Screenshot_20261202_132615_Meshtastic.jpg" alt="Conversa direta com nl01" width="320">

   *Conversa direta com nl01 e indicação do estado das mensagens.*

4. Consulte o estado da mensagem. Abra seus detalhes para verificar a confirmação de entrega, quando disponível.

   <img src="imagens/Photos-1-001/Screenshot_20261202_132607_Meshtastic.jpg" alt="Detalhes de entrega e ACK" width="320">

   *Detalhes de uma mensagem entregue, com ACK retransmitido por n003.*

5. Confira o texto no aparelho de destino. A confirmação de entrega não indica que a mensagem foi lida pela pessoa.

Se aparecer `Channel/key mismatch`, consulte o [diagnóstico de chaves de mensagens diretas](experimentos/chaves.md).

## 7. Compartilhar a localização do celular

O Heltec V3 não possui GPS integrado. Para fornecer a posição do celular à mesh:

1. Abra **Configurações → Aplicação**.
2. Localize **Fornecer localização para mesh**.

   <img src="imagens/Screenshot_20261204_153230_Meshtastic.jpg" alt="Configuração Fornecer localização para mesh no Android" width="320">

   *Opção de compartilhamento da localização do celular, mostrada desativada.*

3. Ative a opção e conceda a permissão de localização no Android.
4. Mantenha o aplicativo conectado à placa.
5. Em outro nó, confira se a posição e o horário da atualização mudaram.

O compartilhamento da posição do celular ainda não foi validado na montagem utilizada. Uma posição antiga na lista de nós não confirma uma atualização recente.

## 8. Consultar posição e telemetria

1. Abra a lista de nós e selecione o nó desejado.
2. Consulte os dados disponíveis, como posição, altitude e métricas ambientais.

   <img src="imagens/Photos-1-001/Screenshot_20261202_133326_Meshtastic.jpg" alt="Posição e telemetria do nl01 na lista de nós" width="320">

   *Dados do nl01, com distância de 1,8 km e altitude de 16 m MSL.*

3. Confira a data ou o horário da última atualização antes de interpretar os valores. A distância apresentada não comprova, por si só, alcance direto por LoRa.

   <img src="imagens/Screenshot_20261208_104123_Meshtastic.jpg" alt="Métricas ambientais do nl01 com temperatura e pressão" width="320">

   *Detalhes do nl01 com temperatura de 29 °C e pressão de 1.005 hPa, sem horário da medição visível.*

   <img src="imagens/Screenshot_20261208_104128_Meshtastic.jpg" alt="Posição do nl01 no mapa com atualização de 25 de novembro" width="320">

   *Posição do nl01 com atualização de 25 de novembro e distância exibida de 1,7 km; a captura de 08/12 não comprova atualização recente.*



Referências: [conexões no Android](https://meshtastic.org/docs/software/android/user/connections/) e [mensagens e canais](https://meshtastic.org/docs/software/android/user/messages-and-channels/).
