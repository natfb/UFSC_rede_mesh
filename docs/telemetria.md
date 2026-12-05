# Módulo de telemetria

O módulo de telemetria do Meshtastic coleta métricas do dispositivo, como bateria e ocupação do canal, e leituras de sensores suportados. Nos testes do projeto, foi usado para temperatura e pressão no LilyGO.

## Configuração

Sensores I²C suportados são detectados na inicialização. No Android, abra **Configurações → Telemetria**. Habilite a medição ambiental, defina o intervalo de envio e, se quiser acompanhar na placa, habilite a tela ambiental.

Pela CLI, substitua a porta pelo dispositivo conectado:

```bash
PORTA="/dev/serial/by-id/SEU_DISPOSITIVO"
meshtastic --port "$PORTA" \
  --set telemetry.environment_measurement_enabled true \
  --set telemetry.environment_screen_enabled true \
  --set telemetry.environment_update_interval 1800
```

O exemplo envia a cada 1800 segundos, ou 30 minutos. Não é o intervalo comprovado da montagem fotografada. Mostrar no display e enviar pela malha são opções distintas. Confira os campos na versão instalada.

Referência: [configuração oficial de telemetria](https://meshtastic.org/docs/configuration/module/telemetry/).

## Resultado na montagem

Na foto de 25/11/2026, o display ligado ao LilyGO mostra **27,0 °C** e **1018 hPa**. Ao lado está o módulo sensor na protoboard. A imagem documenta a montagem e a apresentação de dados ambientais. A marcação do componente não permite distinguir com segurança BME280 de BMP280; o modelo exato ainda precisa ser confirmado.

![LilyGO conectado ao sensor e ao display com temperatura e pressão](imagens/20261125_222205.jpg)

*Figura 1 — Montagem com sensor e display na protoboard. A tela apresenta temperatura e pressão. Foto de 25/11/2026.*

![Montagem completa do LilyGO com protoboard e antena externa](imagens/20261125_222412.jpg)

*Figura 2 — Vista da montagem com LilyGO, sensor, display e antena externa com cabo e base. Foto de 25/11/2026.*

O módulo de telemetria é um recurso do firmware; a pequena placa na protoboard é o módulo físico do sensor. A foto não permite reconstruir com segurança todos os pinos e fios. Falta um esquema de ligação identificado para reproduzir a montagem.

A [captura de dados do nl01 no aplicativo](experimentos/evidencias-dezembro.md#posição-e-telemetria-do-nl01), salva em 02/12/2026, também apresenta temperatura e pressão. São dois registros de dados ambientais, em datas diferentes: não formam uma comparação simultânea entre leitura local e recepção remota e não identificam sozinhos o transporte utilizado.

Para repetir a validação, registre o modelo do sensor, a ligação, a configuração relida e uma leitura local acompanhada da mesma atualização no destinatário. Não foi usado instrumento de referência para avaliar a precisão das medidas.
