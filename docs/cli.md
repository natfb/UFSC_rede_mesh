# Instalação e uso do Meshtastic CLI (Ubuntu)

## Opção 1: com pipx

```bash
sudo apt update
sudo apt install -y pipx
pipx ensurepath
pipx install "meshtastic[cli]"
```

Depois de `pipx ensurepath`, abra outro terminal se o comando ainda não for encontrado.

## Opção 2: com ambiente virtual (venv)

```bash
python3 -m venv ~/.meshtastic-venv
source ~/.meshtastic-venv/bin/activate
pip install "meshtastic[cli]"
```

Use uma das opções. Com `venv`, ative o ambiente nos próximos terminais.

## Checar conexão

Após conectar o dispositivo via USB:

```bash
meshtastic --info
meshtastic --nodes
```

Com mais de uma placa, escolha a porta. No Linux, procure os nomes em `/dev/serial/by-id/`:

```bash
ls -l /dev/serial/by-id/
```

Nos exemplos abaixo, substitua o caminho pela porta encontrada:

```bash
PORTA="/dev/serial/by-id/SEU_DISPOSITIVO"
meshtastic --port "$PORTA" --info
```

`--info` pode mostrar configurações sensíveis. Revise a saída antes de colocá-la em um relatório.

## Nomes e mensagens

```bash
meshtastic --port "$PORTA" --set-owner "Meshtastic nh01"
meshtastic --port "$PORTA" --set-owner-short "nh01"
meshtastic --port "$PORTA" --sendtext "LOS Test 1"
meshtastic --port "$PORTA" --ch-index 1 --sendtext "Teste Alerta 001"
```

O último exemplo pressupõe que o canal de índice 1 já existe.

## Ler e alterar configuração

```bash
meshtastic --port "$PORTA" --get lora.modem_preset
meshtastic --port "$PORTA" --set lora.modem_preset LONG_FAST
meshtastic --port "$PORTA" --get lora.modem_preset
```

Confira novamente depois da alteração. Nos ensaios houve escritas por TCP que não foram confirmadas na leitura seguinte.

## Pela rede

Com a placa já conectada ao Wi-Fi:

```bash
meshtastic --host <IP> --nodes
meshtastic --host <IP> --sendtext "Teste TCP 001" --wait-to-disconnect 5
```

Esse IP é um exemplo do laboratório e pode mudar. Consulte as opções da versão instalada com `meshtastic --help`. Referência dos comandos: [guia oficial da CLI](https://meshtastic.org/docs/software/python/cli/).
