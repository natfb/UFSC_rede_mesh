# Como gravar o firmware


## Pelo navegador

> **Atenção:** conecte a antena antes de alimentar a placa, seja por USB ou bateria. Transmitir sem antena pode danificar permanentemente o circuito de rádio. Mantenha a antena conectada enquanto a placa estiver ligada.

1. Com a placa desligada, conecte a antena. Só depois ligue a placa ao computador com um cabo USB de dados.
2. Feche programas que estejam usando a porta serial, incluindo o monitor e a CLI.
3. Abra o [Meshtastic Web Flasher](https://flasher.meshtastic.org/) no Chrome ou Edge.
4. Selecione o modelo exato da placa e a versão de firmware. Anote a versão escolhida.

   ![Web Flasher com T-Beam e versão selecionados](imagens/Screenshot%20From%202026-12-04%2014-46-32.png)

   *Seleção de LILYGO T-Beam e firmware 2.7.26.54e0d8d Beta no flasher.*

5. Escolha a opção de gravação indicada pelo flasher e autorize o acesso à porta USB da placa.

   ![Pedido de acesso a uma porta serial pelo navegador](imagens/image.png)

   *Janela de autorização da porta serial. Selecione a porta correspondente à placa conectada.*

6. Espere a gravação terminar e a placa reiniciar.
7. Conecte novamente pelo aplicativo, CLI ou cliente web. Confira a versão e as configurações.

Uma instalação com apagamento da memória pode remover configurações e cadastros. Antes de atualizar uma placa já usada, guarde a configuração necessária em um backup local. [Instruções oficiais de gravação](https://meshtastic.org/docs/getting-started/flashing-firmware/esp32/web-flasher/).

## Se a placa não aparecer

Confira primeiro o cabo, a porta USB e se outro programa está usando a serial. Se precisar de driver ou de entrar manualmente no modo de gravação, siga as instruções do modelo da placa. Evite copiar uma sequência de botões de outra revisão.

- [Drivers seriais para ESP32](https://meshtastic.org/docs/getting-started/serial-drivers/esp32/)
- [Heltec LoRa 32](https://meshtastic.org/docs/hardware/devices/heltec-automation/lora32/)
- [T-Beam — documentação LILYGO](https://wiki.lilygo.cc/products/t-beam-series/t-beam/)
