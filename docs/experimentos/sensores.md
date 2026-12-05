# Testes com sensores

## MQ-2 no LilyGO T-Beam

O registro anterior relata envio de alerta digital pelo módulo Detection Sensor. Inicialmente os alertas não saíam corretamente ou se repetiam. Foi corrigida a escolha da saída do módulo: o sinal usado passou a ser DO, ligado ao GPIO 13. AO ficou desconectado.

No ensaio foram anotados alimentação do módulo em 5 V, GND comum, pull-up habilitado, gatilho por borda de descida, intervalo mínimo de 60 s e transmissão periódica de estado desabilitada. O texto do alerta era `Gas/Smoke Alarm detected#`.

Essa é a montagem histórica, não uma ligação elétrica revisada: antes de repetir, confira o esquema do módulo MQ-2 e o nível de tensão de DO para compatibilidade com o GPIO do ESP32. Não há registro dessa medição.

O relatório descreve um pacote por acionamento e recepção do texto em outros nós com o canal importado. O contador `txGood` isoladamente não comprova recepção; a observação do texto no destino é a evidência relatada.

O ensaio verificou alerta binário, sem calibração de concentração de gás. Não houve validação como sistema de alarme de segurança.

Referência do recurso usado: [Detection Sensor](https://meshtastic.org/docs/configuration/module/detection-sensor/).

## HTU21D

O relatório registra tentativa no endereço I²C `0x40`, temperatura e umidade zeradas e indicação incorreta de tensão, chegando a `8,2 V`. A identificação como INA219 foi apontada no texto antigo como hipótese de diagnóstico, mas não há log de sondagem preservado que permita confirmar aqui a causa.

Rollback para `2.5.x` e mudança na medição de energia foram sugestões, sem aplicação registrada. Não são procedimentos validados.

## BME280 e telemetria I²C

O BME280 aparece na proposta como sensor da montagem final. As fotos acrescentadas mostram o LilyGO ligado a um módulo sensor na protoboard e o display com **27,0 °C** e **1018 hPa**, em 25/11/2026. Isso acrescenta evidência da montagem e da apresentação de dados ambientais. A foto não permite confirmar o modelo do componente nem atribuir o resultado ao HTU21D da tentativa anterior.

![Sensor e display conectados ao LilyGO](../imagens/20261125_222205.jpg)

*LilyGO com sensor na protoboard e temperatura e pressão apresentadas no display. Foto de 25/11/2026.*

O [módulo de telemetria](../telemetria.md) está descrito em seção própria, com configuração e fotos da montagem com a antena. Ainda faltam identificação exata do sensor, esquema dos pinos e comparação de uma mesma atualização no display e no destino. A captura posterior do nl01 no aplicativo já mostra temperatura e pressão, mas em outro momento.

A documentação atual lista BME280 entre os sensores suportados e explica que o módulo ambiental precisa estar habilitado para enviar leituras. [Telemetria](https://meshtastic.org/docs/configuration/module/telemetry/).

## Canais e chaves

O ensaio do MQ-2 usou um canal com chave compartilhada privada. O texto antigo chamava isso de chave assimétrica; mensagens de canal usam PSK compartilhada, enquanto mensagens diretas têm outro mecanismo nas versões compatíveis. [Criptografia no Meshtastic](https://meshtastic.org/docs/overview/encryption/).

> **Foto e evidência — a adicionar**  
> Foto das ligações revisadas e print de um alerta recebido no destino.
