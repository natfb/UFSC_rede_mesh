# Como usar o cliente web

O cliente web permite configurar a placa e trocar mensagens pelo navegador, com o firmware Meshtastic já instalado. Caso a placa ainda não esteja preparada, siga primeiro o tutorial de [gravação do firmware](firmware.md).

## 1. Preparar a conexão

1. Com a placa desligada, conecte a antena antes de alimentar a placa por USB ou bateria.
2. No computador, abra o Chrome ou o Edge. A disponibilidade de USB e Bluetooth depende do navegador e do sistema operacional.
3. Acesse [client.meshtastic.org](https://client.meshtastic.org/).
4. Escolha uma das formas de conexão descritas a seguir.

## 2. Conectar por USB

1. Conecte a placa ao computador com um cabo USB de dados.
2. Feche o monitor, a CLI, o flasher e outras abas que estejam usando a porta serial.
3. No cliente web, adicione uma conexão e selecione o tipo **Serial/USB**.

   > **Print a adicionar — tipo de conexão:** mostrar a opção Serial/USB na tela de criação da conexão.

4. Abra a seleção de portas. Na janela do navegador, selecione a porta correspondente à placa e autorize o acesso.

   > **Print a adicionar — porta USB:** mostrar a janela do navegador com a porta da placa selecionada, antes de autorizar.

5. Aguarde o carregamento das informações do dispositivo.
6. Confira o nome e o ID do nó antes de alterar a configuração.

   > **Print a adicionar — placa conectada:** mostrar a interface carregada, o estado da conexão e a identificação do nó.

Se nenhuma porta aparecer, confira o cabo de dados, a conexão USB e os drivers da placa. Se a porta estiver ocupada, feche o programa que a está utilizando e tente novamente.

## 3. Alternativa: conectar por Bluetooth

1. Alimente a placa com a antena já conectada e mantenha-a próxima ao computador.
2. Ative o Bluetooth do computador. Desconecte o aplicativo do celular se ele estiver conectado à mesma placa.
3. No cliente web, adicione uma conexão do tipo **Bluetooth**.
4. Na janela de busca do navegador, selecione a placa e autorize a conexão. Conclua o pareamento se o sistema solicitar.

   > **Print a adicionar — busca Bluetooth:** mostrar a janela do navegador com a placa disponível para conexão.

5. Aguarde o carregamento das informações e confira o nome e o ID do nó.

Se a opção Bluetooth não estiver disponível no navegador ou no sistema, utilize a conexão USB.

## 4. Configurar o rádio

1. Com a conexão ativa, abra as configurações do dispositivo e localize **LoRa**.
2. Selecione a região **BR_902**, utilizada nos testes.
3. Configure o mesmo preset nas placas participantes. Nos experimentos, foi utilizado principalmente **VERY_LONG_SLOW**.
4. Confira se a frequência ou o slot coincide entre as placas.

   > **Print a adicionar — configuração LoRa:** mostrar a região `BR_902`, o preset e a frequência ou o slot utilizados.

5. Salve as alterações e aguarde a reconexão caso a placa reinicie.

## 5. Configurar os canais

1. Abra a área de canais do dispositivo conectado.
2. Configure o canal utilizado pelo grupo, com o mesmo nome e a mesma chave compartilhada das outras placas.
3. Salve e confira se o canal aparece na lista de conversas.

   > **Print a adicionar — canal configurado:** mostrar o nome do canal na interface, com a chave compartilhada ocultada.

4. Repita a conferência na placa de destino.

A configuração pode ser preparada pelo [aplicativo Android](aplicativo.md#4-configurar-o-canal-de-mensagens) antes da conexão ao cliente web.

## 6. Enviar e receber mensagens

1. Mantenha duas placas próximas, com rádio e canal configurados de forma compatível.
2. No cliente web, abra a conversa do canal desejado.
3. Digite uma mensagem identificável, como `Teste web 001`, e envie.
4. No aplicativo ou cliente conectado à placa de destino, abra o mesmo canal e confira se o texto apareceu.
5. Envie uma resposta pela placa de destino e confira o recebimento no cliente web.

   > **Print a adicionar — troca de mensagens:** mostrar a conversa do canal no cliente web com `Teste web 001` e a resposta recebida.

Para mensagem direta, selecione o destinatário na lista de nós e abra a conversa individual. Consulte o estado de entrega e confirme o texto no destino.

Para testar apenas LoRa, mantenha o MQTT desativado nas placas participantes. A presença de um nó na lista não confirma o recebimento da mensagem enviada.

## 7. Encerrar a conexão

1. Use a opção de desconectar no cliente web.
2. Feche a conexão antes de abrir a mesma porta na CLI, no monitor ou no flasher.
3. Se necessário, desligue a placa. Desconecte a antena somente depois de retirar a alimentação.

Referência: [cliente web e compatibilidade de conexões](https://meshtastic.org/docs/software/web-client/).
