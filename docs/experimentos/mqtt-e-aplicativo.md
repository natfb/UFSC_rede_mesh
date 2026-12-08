# Testes de MQTT

O objetivo foi verificar a troca de mensagens por MQTT e sua exibição no aplicativo.

Para repetir a configuração, siga o [guia de Wi-Fi e MQTT](../mqtt.md). O broker é o servidor que recebe e distribui as mensagens.

## Broker local

As duas placas e o computador com Mosquitto estavam na mesma rede Wi-Fi. Primeiro, foi confirmado que ambas publicavam no broker. Depois, foram feitos três testes:

| Teste | Procedimento | Resultado |
| --- | --- | --- |
| Mensagens apenas por MQTT | Desativar a transmissão LoRa nas duas placas e enviar uma mensagem em cada sentido. | As duas mensagens chegaram por MQTT. |
| MQTT desligado no destino | Manter LoRa sem transmitir e desligar MQTT na nh01. Enviar uma mensagem da n003. | A mensagem chegou ao broker, mas não foi recebida pela nh01 nos 35 segundos de espera. |
| MQTT reativado no destino | Reativar MQTT na nh01 e enviar uma nova mensagem. | A mensagem chegou à nh01. |

A transmissão LoRa foi desativada com `lora.tx_enabled=false` e conferida antes dos envios. Os pacotes recebidos indicaram `TRANSPORT_MQTT` e `via_mqtt=true`. Ao final, LoRa e MQTT foram restaurados nas duas placas.

Foi enviada apenas uma mensagem por sentido ou condição. Os resultados confirmam o funcionamento nesses testes, mas não medem a taxa de entrega.

### LoRa até o gateway, depois MQTT

Também foi testada uma placa recebendo por LoRa e encaminhando ao broker. Nesse caso, ela funciona como gateway entre os dois meios.

1. Desativar MQTT na n003 e enviar uma mensagem por LoRa.
2. Conferir a recepção por LoRa na nh01.
3. Conferir a publicação da mesma mensagem no Mosquitto.

O mesmo ID de pacote apareceu na nh01 e no broker, confirmando o caminho **n003 → LoRa → nh01 → MQTT**. Não foi testado o recebimento dessa publicação por uma terceira placa.

## Broker público e hotspot

Para testar placas em redes diferentes, a nh01 usou o hotspot do celular e a n003 permaneceu na rede local. Ambas usaram `broker.hivemq.com`, com o mesmo tópico raiz e conteúdo cifrado, sem TLS.

1. Desativar e conferir a transmissão LoRa da nh01.
2. Enviar uma mensagem da nh01 para a n003.
3. Conferir no destino os indicadores de recepção por MQTT.
4. Restaurar a transmissão LoRa.

A mensagem chegou pelo caminho **nh01 → hotspot → HiveMQ → rede local → n003**, sem transmissão LoRa da origem.

Nesse broker, ainda faltam o teste no sentido inverso e o teste com MQTT desligado no destino. A troca nos dois sentidos foi confirmada apenas com o Mosquitto local.

## Referências

- [Configuração MQTT](https://meshtastic.org/docs/configuration/module/mqtt/)
- [Bloqueio de transmissão LoRa](https://meshtastic.org/docs/configuration/radio/lora/#transmit-enabled)
- [Mensagens no Android](https://meshtastic.org/docs/software/android/user/messages-and-channels/)
- [Inconsistência no ícone MQTT](https://github.com/meshtastic/Meshtastic-Android/issues/3434)
