# Monitor local de nós

Foi feito um painel para acompanhar mensagens, nós e telemetria, com histórico em SQLite. Ele é uma ferramenta auxiliar dos testes; a rede não depende dele para funcionar.

## Executar

Na raiz do repositório, crie um ambiente Python e instale a dependência:

```bash
python3 -m venv code/monitor_nos/.venv
source code/monitor_nos/.venv/bin/activate
python -m pip install -r code/monitor_nos/requirements.txt
python code/monitor_nos/monitor_nos.py --device /dev/serial/by-id/SEU_HELTEC
```

Abra `http://127.0.0.1:8766`. A opção `--port` muda a porta HTTP; `--device` seleciona a serial. Use `--db CAMINHO` para escolher o banco. Por padrão ele fica junto ao script, em `monitor_nos.sqlite3`.

Feche o monitor antes de usar a mesma porta serial em outro programa.

## O que o painel faz

1. Em **Chat direto**, selecione o nó e o canal, digite a mensagem e clique em **Enviar uma vez**. O envio solicita ACK e salva o histórico no SQLite.
2. Em **Envio periódico**, preencha a mensagem, escolha canal e destino e ajuste o intervalo, com mínimo de 30 segundos. Clique em **Iniciar / atualizar** para começar e em **Parar** para encerrar. A opção **Adicionar timestamp** inclui a hora do computador.

![Chat direto, envio periódico e lista de nós no monitor](imagens/Screenshot%20From%202026-12-07%2011-38-11.png)

3. Na tabela **Nós**, acompanhe identificação, última observação, posição e telemetria disponíveis.
4. Em **Pacotes recentes**, confira origem, canal e informações de recepção dos pacotes. O painel mantém os 300 mais recentes em memória e guarda o histórico no SQLite.

![Tabela de pacotes recentes do monitor](imagens/Screenshot%20From%202026-12-07%2011-38-17.png)

O contador “Enviadas” conta solicitações aceitas pela biblioteca. Para saber se o destino recebeu, acompanhe ACK e registros no receptor. O indicador “via MQTT” reflete a marca do pacote disponível ao monitor.

## Acessar o monitor pela internet com ngrok

No teste de 05/11/2026, o ngrok foi usado para abrir o painel à distância, com autenticação por usuário e senha. O nó permaneceu conectado por USB ao computador que executava o monitor. O acesso pelo navegador seguiu este caminho:

```text
Navegador remoto → endereço HTTPS do ngrok → monitor na porta 8766 → nó por USB
```

1. Instale o ngrok e configure o token da conta conforme o [guia de instalação](https://ngrok.com/docs/getting-started/).
2. Inicie o monitor pelo comando da seção anterior e confira o painel em `http://127.0.0.1:8766`.
3. Crie `code/monitor_nos/ngrok-policy.yml`, substituindo o usuário e a senha do exemplo por credenciais próprias:

   ```yaml
   on_http_request:
     - actions:
         - type: basic-auth
           config:
             credentials:
               - "SEU_USUARIO:SUA_SENHA_FORTE"
   ```

   Esse arquivo é ignorado pelo Git. No Linux, restrinja sua leitura:

   ```bash
   chmod 600 code/monitor_nos/ngrok-policy.yml
   ```

4. Em outro terminal, na raiz do repositório, abra o túnel:

   ```bash
   ngrok http 8766 --traffic-policy-file code/monitor_nos/ngrok-policy.yml
   ```

5. Copie o endereço HTTPS mostrado pelo ngrok. Abra esse endereço em outro computador ou no celular usando os dados móveis e informe o usuário e a senha configurados.

   > **Print a adicionar — acesso remoto:** mostrar o painel aberto pelo endereço HTTPS, com o estado do nó conectado e os pacotes recebidos.

O computador precisa continuar ligado, conectado à internet e ao rádio, com o monitor e o ngrok em execução. Pelo endereço remoto ficam disponíveis as mesmas funções do painel local, incluindo envio de mensagens. Para encerrar o acesso, use `Ctrl+C` no terminal do ngrok.

A autenticação utilizada é a ação [Basic Auth do ngrok](https://ngrok.com/docs/gateway/traffic-policy/actions/basic-auth).

## Alterar a interface

A interface compilada já acompanha o código. Depois de editar `code/monitor_nos/monitor_nos.jsx`, recompile:

```bash
cd code/monitor_nos
npm ci
npm run build
```

O código está em [code/monitor_nos](../code/monitor_nos/). Integração utilizada: [biblioteca Python do Meshtastic](https://meshtastic.org/docs/software/python/cli/).
