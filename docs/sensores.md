# Sensores e telemetria

> **Nota:** a leitura dos sensores compatíveis e o envio dos dados são realizados pelo próprio firmware Meshtastic. Os comandos deste tutorial configuram seus módulos; não é necessário instalar um programa separado nas placas para esses testes.

## Sensores compatíveis

Escolha o sensor pela grandeza que deseja medir e confira o suporte na versão instalada do firmware. A tabela traz exemplos da [lista do Meshtastic](https://meshtastic.org/docs/configuration/module/telemetry/#currently-supported-sensor-types).

| Sensor | Medições | Endereço I²C listado |
| --- | --- | --- |
| BME280 | Temperatura, umidade e pressão | `0x76` ou `0x77` |
| BMP280 | Temperatura e pressão | `0x76` ou `0x77` |
| AHT10 / AHT20 | Temperatura e umidade | `0x38` |
| SHT31 | Temperatura e umidade | `0x44` ou `0x45` |
| MCP9808 | Temperatura | `0x18` |
| INA219 / INA226 / INA260 | Corrente e tensão | `0x40`, `0x41` ou `0x43` |
| VEML7700 | Iluminância | `0x10` |
| PMSA003I | Material particulado | `0x12` |

## Esquema de ligação do T-Beam

1. Desconecte o USB e a bateria. Confira a tensão do módulo e a revisão da placa no [pinout da LILYGO](https://wiki.lilygo.cc/products/t-beam-series/t-beam/#pin-diagram).
2. Ligue o GND ao terra comum e o VCC à alimentação indicada para o módulo. No barramento do display do T-Beam V1.1, SDA (dados) usa o GPIO 21 e SCL (relógio) usa o GPIO 22.
3. Para compartilhar essas linhas com o display, confira se os endereços I²C são diferentes e se os resistores de pull-up mantêm SDA e SCL em 3,3 V. Se o sensor também aceitar SPI, selecione o modo I²C conforme a documentação do módulo.

![T-Beam ligado a um sensor e a um display na protoboard](imagens/measure-temp-and-humidity-with-dht22%20(1).png)

*O sensor e o display compartilham o barramento I²C. O fio roxo representa SDA e o verde, SCL.*

4. Confira as ligações, conecte a antena e só então alimente a placa. O firmware procura os sensores ao iniciar.

## Enviar as leituras

1. No Android, abra **Configurações → Telemetria**, habilite a medição ambiental e escolha o intervalo de envio. Para ver as leituras na placa, habilite também a tela ambiental.

   <img src="imagens/Screenshot_20261208_104102_Meshtastic.jpg" alt="Configuração de telemetria com medição ambiental e campo de intervalo" width="320">

   *Opções de medição ambiental e intervalo de envio, mostradas sem conexão com o rádio e com a medição desativada.*

2. Pela CLI, a configuração equivalente usa a porta da placa em `$PORTA`. Neste exemplo, o intervalo é de 30 minutos.

   ```bash
   meshtastic --port "$PORTA" \
     --set telemetry.environment_measurement_enabled true \
     --set telemetry.environment_update_interval 1800 \
     --set telemetry.environment_screen_enabled true
   ```

3. Em outro nó, abra a telemetria da placa com o sensor. Aguarde o próximo envio e compare o horário e os valores com a leitura local. Para testar o enlace LoRa, desative o MQTT durante o ensaio.

   <img src="imagens/Screenshot_20261208_104123_Meshtastic.jpg" alt="Métricas ambientais do nl01 com 29 graus Celsius e 1.005 hectopascais" width="320">

   *Leitura exibida para nl01: 29 °C e 1.005 hPa. O horário da medição não aparece na tela.*

## Resultados dos testes

**Sensor ambiental.** O display do LilyGO mostrou **27,0 °C e 1018 hPa**. O aplicativo também exibiu temperatura e pressão em uma atualização diferente. A precisão das leituras não foi medida.

![Leitura de temperatura e pressão no display do LilyGO](imagens/20261125_222205.jpg)

### HTU21D: sensor sem suporte

O HTU21D não tem suporte no módulo de telemetria do Meshtastic consultado. Por isso, conectar o sensor ao barramento I²C não basta para obter leituras de temperatura e umidade: o firmware precisa saber interpretar seus dados.

No teste, a temperatura e a umidade ficaram zeradas e apareceu uma tensão de `8,2 V`. A hipótese é que o firmware tenha confundido o HTU21D com um INA219, sensor de corrente e tensão que também pode usar o endereço `0x40`.

Fonte: [sensores compatíveis com a telemetria do Meshtastic](https://meshtastic.org/docs/configuration/module/telemetry/#currently-supported-sensor-types).

### MQ-2 no LilyGO T-Beam

O MQ-2 foi usado como detector de gás. Quando o sinal do sensor cruza o limiar ajustado no módulo, a saída digital **DO** muda de estado. O T-Beam lê apenas esse estado pelo GPIO. Por isso, o aplicativo recebe um alerta, sem valor de concentração em ppm. A saída analógica **AO** ficou desconectada no ensaio.

No Android, em **Configurações → Detection Sensor**, duas opções controlam a leitura do pino:

- **Use Pull-up** mantém a entrada em nível alto quando o sensor deixa a linha livre. Um *pull-down* faz o inverso e mantém a entrada em nível baixo. Desativar o pull-up interno não ativa um pull-down.
- **Detection Triggered High** define qual nível dispara o alerta. No teste, essa opção ficou desativada porque a saída DO passava de alto para baixo no acionamento. O ajuste de sensibilidade do MQ-2 é feito no próprio módulo sensor.

**Resultado.** Com o GPIO 13, pull-up ativo, intervalo mínimo de 60 segundos e envio periódico desativado, cada acionamento gerou a mensagem `Gas/Smoke Alarm detected#`, recebida pelos outros nós do canal. O MQ-2 foi alimentado em 3K3 V com GND comum. A tensão da saída DO precisa ser verificada antes de repetir a ligação ao GPIO de 3,3 V.

<img src="/docs/imagens/Inserir%20um%20pouquinho%20de%20texto.png" alt="alerta no aplicativo" width="420">

*Mensagem no canal de alerta após a detecção de gás.*

![esquematico mq-2](/docs/imagens/measure-gas-with-mq-2.png)
*Esquematico da montagem do sensor MQ-2, ligado com DO no pino 13.*

**Outros sensores sem I²C.** Um contato magnético de porta ou um detector de movimento com saída digital compatível pode usar o mesmo recurso. Basta que a abertura ou o movimento produza um nível alto ou baixo no pino monitorado. Para transmitir um valor numérico, como uma tensão ou uma temperatura, o firmware precisa ter suporte à leitura e à interpretação do sinal daquele sensor. [Documentação do Detection Sensor](https://meshtastic.org/docs/configuration/module/detection-sensor/).


