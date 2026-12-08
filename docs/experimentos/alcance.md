# Módulo de teste de distância (Range Test) e suas limitações

O Range Test foi investigado para automatizar os testes de alcance. Foram utilizados presets como `VERY_LONG_SLOW`, mas ainda não foi realizado um ensaio controlado para medir a distância máxima ou comparar quantitativamente antenas e presets.

## Funcionamento e configuração

Um emissor envia pacotes sequenciais; um receptor acompanha a chegada. Habilite o módulo nos dois, inclusive para visualizar os testes nos clientes. `sender` define o intervalo em segundos; zero desliga a emissão.

| Campo | Função |
| --- | --- |
| `range_test.enabled` | Habilita o módulo |
| `range_test.sender` | Intervalo de envio |
| `range_test.save` | Grava CSV na placa |
| `range_test.clear_on_reboot` | Apaga CSV ao reiniciar |

No Android, a configuração fica em **Configurações → Range Test**. Os comandos abaixo exemplificam um emissor a cada 60 segundos e um receptor sem gravação:

```bash
EMISSOR="/dev/serial/by-id/SEU_EMISSOR"
RECEPTOR="/dev/serial/by-id/SEU_RECEPTOR"
meshtastic --port "$EMISSOR" \
  --set range_test.enabled true --set range_test.sender 60
meshtastic --port "$RECEPTOR" \
  --set range_test.enabled true --set range_test.sender 0 --set range_test.save false
```

## Limitações documentadas

- O tráfego ocupa tempo de rádio; intervalos curtos sobrecarregam a malha. O módulo desliga automaticamente após oito horas.
- A gravação na placa é exclusiva de ESP32; a documentação recomenda desativá-la ao usar aplicativos Android/Apple.
- O `rangetest.csv` só é criado após recepção. A escrita para quando restam menos de 50 kB.
- `clear_on_reboot` pode apagar resultados. Baixe o CSV por Wi-Fi em `http://IP_DA_PLACA/rangetest.csv` antes de perdê-los.
- Coordenadas úteis dependem da posição disponível e da precisão configurada.

Fonte dos campos e limites: [documentação oficial do Range Test](https://meshtastic.org/docs/configuration/module/range-test/).

## Limitação encontrada no T-Beam

O T-Beam `nl01`, com firmware `2.7.26.54e0d8d`, aceitava a configuração do Range Test, mas não enviava pacotes automáticos: o módulo estava excluído da compilação instalada. A limitação era desse firmware, não do modelo T-Beam.

Uma mensagem manual chegou ao Heltec por LoRa, sem MQTT, confirmando o funcionamento do enlace naquele teste. O CSV não foi validado e não houve troca de firmware.

Fonte: [configuração ESP32 da versão examinada](https://github.com/meshtastic/firmware/blob/v2.7.26.54e0d8d/variants/esp32/esp32.ini).

## Encerramento do ensaio

Ao terminar, desligue a emissão e o módulo e confira os valores em nova conexão:

```bash
meshtastic --port "$EMISSOR" \
  --set range_test.sender 0 --set range_test.enabled false
meshtastic --port "$RECEPTOR" --set range_test.enabled false
meshtastic --port "$EMISSOR" --get range_test.sender
meshtastic --port "$RECEPTOR" --get range_test.enabled
```

O intervalo de 60 s dos exemplos não é uma garantia de adequação para todos os presets. `LONG_SLOW` e `VERY_LONG_SLOW` são opções distintas; no projeto foi usado principalmente `VERY_LONG_SLOW`, com maior tempo ocupado por pacote. Aumentar o tempo de transmissão não garante superar os obstáculos encontrados. [Configuração LoRa](https://meshtastic.org/docs/configuration/radio/lora/).
