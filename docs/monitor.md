# Monitor local de nós

Foi feito um painel para acompanhar mensagens, nós e telemetria, com histórico em SQLite. Ele é uma ferramenta auxiliar dos testes; a rede não depende dele para funcionar.

## Executar a cópia local

O código ainda está em `archive/monitor_nos/`, ignorado pelo Git. Os comandos abaixo funcionam somente em uma cópia que contenha esses arquivos. O monitor não foi migrado para a documentação.

Na raiz do repositório, com o ambiente Python ativado:

```bash
pip install meshtastic
python archive/monitor_nos/monitor_nos.py --device /dev/serial/by-id/SEU_HELTEC
```

Abra `http://127.0.0.1:8766`. A opção `--port` muda a porta HTTP; `--device` seleciona a serial. Use `--db CAMINHO` para escolher o banco. Por padrão ele fica junto ao script, em `monitor_nos.sqlite3`.

Feche o monitor antes de usar a mesma porta serial em outro programa.

## O que o painel faz

- Mostra os 300 pacotes mais recentes e mantém registros no SQLite.
- Envia mensagens periódicas com intervalo mínimo de 30 s.
- Permite escolher canal, destino e inclusão de timestamp.
- Tem chat direto que pede ACK e salva o histórico.

O contador “Enviadas” conta solicitações aceitas pela biblioteca. Para saber se o destino recebeu, acompanhe ACK e registros no receptor. O indicador “via MQTT” reflete a marca do pacote disponível ao monitor.

Na sessão de 05/11/2026, a API do painel respondeu como conectada e foi usado ngrok para acesso remoto com Basic Auth. O endereço daquela sessão era temporário. A política de autenticação permanece local; não faz parte desta documentação.

Base: código e `MONITOR_NOS.md` da cópia arquivada. Integração utilizada: [biblioteca Python do Meshtastic](https://meshtastic.org/docs/software/python/cli/).
