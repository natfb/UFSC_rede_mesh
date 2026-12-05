# Ensaio com três Heltec — 04/11/2026

O ensaio ampliou a montagem para três Heltec V3 com `2.7.26.54e0d8d`: A/nh01 (`!faa06b3c`), B/nh02 (`!fa6f1568`) e C/n003 (`!faa01a30`). B foi designado intermediário. Essa designação indica a função pretendida; não comprova que o percurso final por ele tenha sido validado.

## Configuração e leituras

A região e o preset, inicialmente lidos como 26 e 2, foram identificados pelos enums da CLI como `BR_902` e `VERY_LONG_SLOW`. A estava como `CLIENT`, hop limit 3, RX boosted gain e TX LoRa ativos, com MQTT em `broker.hivemq.com` e root `ufsc-lab-mqtt-20261030`.

O canal “Alerta” tinha uplink/downlink, enquanto o primário estava sem esses encaminhamentos. O canal foi copiado de C para B em memória. Uma comparação posterior confirmou a mesma PSK nos três nós, sem expor a chave.

Foi solicitado `lora.tx_power=0` em A, mas a releitura retornou 30. A potência efetivamente radiada não foi medida. Portanto, o registro não comprova a potência real nem permite afirmar que a solicitação resultou em 0 dBm.

A foi configurado para Range Test a cada 120 s, com gravação desligada. C e B foram configurados como receptores, com envio zero e gravação habilitada. As configurações foram relidas, mas emissão, recepção e CSV desse arranjo ainda não tinham sido validados.

## Tentativa de isolar MQTT

Com TX LoRa de B e C desligado, `MQTT-CB-20261104-02` chegou a B com `viaMqtt=True`, mas `transportMechanism=TRANSPORT_LORA`. A continuava disponível e poderia retransmitir por rádio. Logo, desligar apenas os transmissores das duas pontas não isolou o caminho em uma rede com terceiro nó.

Na continuação, tentou-se desligar TX de A por TCP. A CLI informou escrita, mas a releitura continuou em `True`, acompanhada de instabilidade `Broken pipe`. O isolamento dos três não foi obtido.

C publicou no seu próprio tópico HiveMQ duas vezes, uma delas com seu TX LoRa desligado, confirmando uplink direto de C. Não foi observada publicação própria de B na janela consultada. SSID, senha e Wi-Fi habilitados não foram tratados como prova de associação ou de conexão ao broker.

## Teste curto por rádio

Com TX LoRa ligado em B e C, `RF-CB-20261104-01` foi recebido em B com `TRANSPORT_LORA` e RSSI `-24 dBm`. O envio inverso não foi observado em C na janela de aproximadamente 12 s. A amostra de um pacote e a janela curta não permitem calcular confiabilidade nem identificar a causa da ausência.

TX de B e C foi restaurado e confirmado como ativo ao fim das tentativas. O ensaio não comprovou entrega entre todos os pares nem retransmissão exclusiva por B. O passo seguinte previsto era verificar o Wi-Fi de B e repetir com isolamento de todos os participantes.

Referências para interpretar os parâmetros: [LoRa](https://meshtastic.org/docs/configuration/radio/lora/), [MQTT](https://meshtastic.org/docs/configuration/module/mqtt/) e [papéis dos dispositivos](https://meshtastic.org/docs/configuration/radio/device/). Os acontecimentos descritos são dos registros do projeto.
