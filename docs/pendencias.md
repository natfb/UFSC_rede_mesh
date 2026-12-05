# O que falta testar

## Comunicação e alcance

- Medir alcance e taxa de entrega, registrando distância, obstáculos, antenas e preset.
- Repetir o ensaio com três nós e controle do intermediário ligado/desligado. A captura de rastreamento já mostra nh01 → n003 → nl01 e o retorno.
- Ampliar as amostras de MQTT local e repetir o sentido inverso no broker público com TX LoRa bloqueado.
- Testar mensagens diretas nl01 ↔ n003 depois da correção do contato.

## Aplicativo e localização

- Investigar `#invalid` separadamente da entrega do texto.
- Repetir o teste de mensagens no celular com conexão e horários registrados.
- Verificar o que acontece com mensagens recebidas enquanto o celular está desconectado. A anotação original foi: “quando conecto meu celular as mensagens antigas não são recuperadas”.
- Validar o compartilhamento de posição do celular para o Heltec.
- Completar os prints de região, preset e canais; as capturas de conexão, entrega e posição já foram incluídas no [guia do aplicativo](aplicativo.md).

## Sensores e montagem

- Identificar o sensor I²C que funcionou nos testes antigos.
- Completar o esquema de ligação do módulo ambiental fotografado e identificar seu modelo. As fotos já mostram temperatura e pressão no display; falta correlacionar uma mesma atualização com a recepção no destino.
- Revisar o nível elétrico de DO no MQ-2 antes de repetir a montagem.
- Conferir os rótulos físicos e IDs de todas as placas.

## Documentação

- Completar o esquema dos pinos das ligações. As fotos de placas, sensor e antenas já foram incluídas em [hardware](hardware.md) e [telemetria](telemetria.md).
- Preencher local, quantidade de pacotes e duração dos próximos ensaios.
- Se o monitor continuar no projeto, mover seu código para uma pasta versionada e atualizar o [guia de execução](monitor.md).
