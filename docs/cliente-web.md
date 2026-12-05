# Como usar o cliente web

O cliente web permite configurar a placa e trocar mensagens pelo navegador. O flasher grava o firmware; o cliente web é usado depois, com o Meshtastic já instalado.

## Por USB

1. Conecte a placa com um cabo de dados.
2. Feche o monitor, a CLI e outras abas que estejam usando a serial.
3. Abra [client.meshtastic.org](https://client.meshtastic.org/) no Chrome ou Edge.
4. Adicione uma conexão do tipo serial/USB.
5. Selecione a porta da placa e autorize o acesso.
6. Confira a identificação do nó e espere carregar as informações.
7. Abra os canais e envie uma mensagem de teste para outra placa.

## Pela rede ou Bluetooth

Para conexão por rede, a placa ESP32 precisa estar conectada ao Wi-Fi e acessível pelo computador. Informe o endereço da placa no tipo de conexão de rede. Ao usar o cliente hospedado por HTTPS, pode ser necessário acessar primeiro `https://IP_DA_PLACA/` para aceitar o certificado local.

Bluetooth depende do suporte a Web Bluetooth no navegador e no sistema. Se a opção não estiver disponível, use USB.

Fonte: [cliente web e compatibilidade](https://meshtastic.org/docs/software/web-client/).

## Conferir o recebimento

Envie um texto novo e confira o destino. Ver o nó na lista não confirma que ele recebeu essa mensagem. Este guia foi conferido na documentação; não há ensaio de uso do cliente web registrado nos arquivos antigos.
