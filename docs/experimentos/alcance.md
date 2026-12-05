# Módulo de teste de distância (Range Test) e suas limitações

O Range Test foi investigado para automatizar os testes de alcance. Nas tarefas iniciais: “testei os protocolos very_long_slow por exemplo, mas não fiz nenhum teste rigoroso”. Os registros ainda não permitem informar uma distância máxima ou comparar quantitativamente antenas e presets.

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

No diagnóstico de **22/10/2026**, o T-Beam V1.1 `nl01` estava com firmware `2.7.26.54e0d8d`. A compilação ESP32 examinada excluía Range Test por `MESHTASTIC_EXCLUDE_RANGETEST=1`.

A CLI aceitava `enabled=true` e `sender=60`, e esses valores apareciam na leitura seguinte, mas não eram gerados os pacotes automáticos. Reiniciar e reativar a configuração não resolveu. Uma mensagem manual chegou ao Heltec diretamente por LoRa, sem MQTT, mostrando que o enlace funcionava naquele teste.

O Heltec V3 `nh02` incluía o módulo e estava configurado como receptor. O CSV não foi validado porque o T-Beam não emitia a sequência. Não foi feita troca de firmware nesse diagnóstico.

A limitação era da compilação instalada, não uma incapacidade de todo T-Beam. Fonte da versão examinada: [configuração ESP32 em v2.7.26.54e0d8d](https://github.com/meshtastic/firmware/blob/v2.7.26.54e0d8d/variants/esp32/esp32.ini).

## Tentativas posteriores com Heltec

Em **04/11/2026**, nh01 foi configurado como emissor com intervalo de 120 s; n003 e nh02, como receptores. As configurações foram relidas, mas a emissão, a recepção e a gravação do CSV dessa montagem ainda não tinham sido verificadas. O [registro com três Heltec](tres-nos.md) detalha essa etapa.

Em outra sessão, foram observadas mensagens `seq ...` no aplicativo conectado à nh01, atribuídas ao n003, que estava com `sender=60`. Portanto, houve emissão observada em Heltec, embora isso não tenha produzido uma série de campo com distâncias e perdas medidas. A tentativa de pausar o emissor por TCP não persistiu; a pausa foi confirmada depois por USB. Veja a [investigação de mensagens no aplicativo](mqtt-e-aplicativo.md#mensagens-no-aplicativo).

## Limites da interpretação do resultado

Receber uma sequência mostra que aquele pacote chegou naquela condição. Para avaliar o projeto, adotamos os seguintes cuidados de método:

| Questão | Como tratar no ensaio |
| --- | --- |
| Alcance direto ou retransmissão? | Controlar todos os intermediários ligados e registrar a rota disponível |
| LoRa ou MQTT? | Desligar MQTT em todos os participantes no teste de rádio |
| Pacotes perdidos | Registrar quantos foram realmente enviados, IDs únicos recebidos e janela de observação |
| Posição | Registrar coordenadas ou pontos manuais; não usar uma posição antiga como local atual |
| Comparação de antenas | Manter posição, altura, rádio, preset e alimentação constantes |
| Mudança de configuração | Conferir por nova leitura e observar os pacotes antes de ir a campo |

Esses cuidados decorrem dos problemas dos nossos testes: um terceiro nó podia retransmitir, alterações por TCP nem sempre persistiam e a distância exibida no cadastro não comprovava um enlace direto. A captura com **1,8 km** apresentada nas [evidências de dezembro](evidencias-dezembro.md) não foi adotada como alcance validado do Range Test.

Também não se deve confundir o intervalo entre pacotes com latência, nem uma sequência recebida com medição da taxa de entrega. Para calcular essa taxa, é necessário conhecer o total enviado na mesma condição. Os testes disponíveis ainda não fornecem essa série.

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
