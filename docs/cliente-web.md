# Como usar o cliente web

O cliente web permite configurar a placa e trocar mensagens pelo navegador, com o firmware Meshtastic já instalado. Caso a placa ainda não esteja preparada, siga primeiro o tutorial de [gravação do firmware](firmware.md).

As imagens externas ilustram o procedimento e podem apresentar uma versão diferente da interface. As configurações mostradas nessas imagens são exemplos.

## 1. Preparar a conexão

1. Com a placa desligada, conecte a antena antes de alimentar a placa por USB ou bateria.
2. No computador, abra o Chrome ou o Edge. A disponibilidade de USB e Bluetooth depende do navegador e do sistema operacional.
3. Acesse [client.meshtastic.org](https://client.meshtastic.org/).
   ![Visão geral do cliente web](imagens/webUI-edcfc22f05538225d028a3c8f08ead37.webp)

   *Exemplo da interface. Fonte: [Meshtastic](https://meshtastic.org/docs/software/web-client/).*

4. Escolha uma das formas de conexão descritas a seguir.

## 2. Conectar por USB

1. Conecte a placa ao computador com um cabo USB de dados.
2. Feche o monitor, a CLI, o flasher e outras abas que estejam usando a porta serial.
3. No cliente web, adicione uma conexão e selecione o tipo **Serial/USB**.

   ![Botão New Connection](imagens/1_627dcd0c-5a6b-4e34-b009-aab3836afcd7.avif)

   *Criação de uma conexão no cliente web. Fonte: [Rokland](https://store.rokland.com/pages/meshtastic-web-client-device-config-guide).*

   ![Aba Serial e botão New device](imagens/2_76a8d8b5-17ed-44b2-b080-ff2091ee6343.avif)

   *Seleção de conexão serial. Fonte: [Rokland](https://store.rokland.com/pages/meshtastic-web-client-device-config-guide).*

4. Abra a seleção de portas. Na janela do navegador, selecione a porta correspondente à placa e autorize o acesso.

   ![Janela do navegador para selecionar a porta serial](imagens/3_0cb0a792-45cc-49c0-8e3c-56411d154cdc.avif)

   *Exemplo de seleção da porta USB; o nome da porta depende da placa e do sistema. Fonte: [Rokland](https://store.rokland.com/pages/meshtastic-web-client-device-config-guide).*

5. Se a janela de conexão listar o dispositivo autorizado, selecione-o. Aguarde o carregamento das informações do dispositivo.

   ![Dispositivo autorizado na lista de conexões seriais](imagens/4_0f101c2f-46f3-491b-a9d0-7bd4e7904e59.avif)

   *Seleção do dispositivo autorizado. Fonte: [Rokland](https://store.rokland.com/pages/meshtastic-web-client-device-config-guide).*
6. Confira o nome e o ID do nó antes de alterar a configuração.

   ![Interface com identificação do nó e menu Config](imagens/5_5ca20e8d-8f98-4256-823f-f9c5fa691a89.avif)

   *Exemplo da interface após a conexão, com acesso às configurações. Fonte: [Rokland](https://store.rokland.com/pages/meshtastic-web-client-device-config-guide).*

Se nenhuma porta aparecer, confira o cabo de dados, a conexão USB e os drivers da placa. Se a porta estiver ocupada, feche o programa que a está utilizando e tente novamente.

## 3. Alternativa: conectar por Bluetooth

1. Alimente a placa com a antena já conectada e mantenha-a próxima ao computador.
2. Ative o Bluetooth do computador. Desconecte o aplicativo do celular se ele estiver conectado à mesma placa.
3. No cliente web, adicione uma conexão do tipo **Bluetooth**.
4. Na janela de busca do navegador, selecione a placa e autorize a conexão. Conclua o pareamento se o sistema solicitar.

5. Aguarde o carregamento das informações e confira o nome e o ID do nó.

Se a opção Bluetooth não estiver disponível no navegador ou no sistema, utilize a conexão USB.

## 4. Configurar o rádio

1. Com a conexão ativa, abra as configurações do dispositivo e localize **LoRa**.

   ![Aba LoRa no menu Radio Config](imagens/6_413cadc4-7beb-4555-915b-c22fd595590a.avif)

   *Acesso à configuração LoRa. Fonte: [Rokland](https://store.rokland.com/pages/meshtastic-web-client-device-config-guide).*
2. Selecione a região **BR_902**, utilizada nos testes.
3. Configure o mesmo preset nas placas participantes. Nos experimentos, foi utilizado principalmente **VERY_LONG_SLOW**.
4. Confira se a frequência ou o slot coincide entre as placas.

   ![Campo Region e ícone de salvar na configuração LoRa](imagens/last.avif)

   *Exemplo do campo de região e do botão de salvar. A imagem mostra US; para os testes descritos, selecione BR_902. Fonte: [Rokland](https://store.rokland.com/pages/meshtastic-web-client-device-config-guide).*

5. Salve as alterações e aguarde a reconexão caso a placa reinicie.

## 5. Configurar os canais

1. Abra a área de canais do dispositivo conectado.
2. Configure o canal utilizado pelo grupo, com o mesmo nome e a mesma chave compartilhada das outras placas.
3. Salve e confira se o canal aparece na lista de conversas.

4. Repita a conferência na placa de destino.

A configuração pode ser preparada pelo [aplicativo Android](aplicativo.md#4-configurar-o-canal-de-mensagens) antes da conexão ao cliente web.

## 6. Enviar e receber mensagens

1. Mantenha duas placas próximas, com rádio e canal configurados de forma compatível.
2. No cliente web, abra a conversa do canal desejado.
3. Digite uma mensagem identificável, como `Teste web 001`, e envie.
4. No aplicativo ou cliente conectado à placa de destino, abra o mesmo canal e confira se o texto apareceu.
5. Envie uma resposta pela placa de destino e confira o recebimento no cliente web.

Para mensagem direta, selecione o destinatário na lista de nós e abra a conversa individual. Consulte o estado de entrega e confirme o texto no destino.

Para testar apenas LoRa, mantenha o MQTT desativado nas placas participantes. A presença de um nó na lista não confirma o recebimento da mensagem enviada.

## 7. Encerrar a conexão

1. Use a opção de desconectar no cliente web.
2. Feche a conexão antes de abrir a mesma porta na CLI, no monitor ou no flasher.
3. Se necessário, desligue a placa. Desconecte a antena somente depois de retirar a alimentação.

Referência: [cliente web e compatibilidade de conexões](https://meshtastic.org/docs/software/web-client/).
