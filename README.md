# home-server-demo

Servidor simples para monitoramento e redirecionamento de tráfego de home server.

## O que é

Este projeto disponibiliza um servidor Python que executa dois serviços:

- HTTP em `0.0.0.0:80` exibindo uma página estática `ONLINE`.
- UDP em `0.0.0.0:4000` recebendo mensagens e respondendo com um `ECHO:`.

A ideia é demonstrar um home server que pode ser exposto via VPS + túnel WireGuard.

## Arquivos principais

- `server.py` — servidor Python com HTTP e UDP em threads separadas.
- `Dockerfile` — imagem Docker baseada em `python:3.13-alpine`.
- `docker-compose.yaml` — orquestra o container e mapeia as portas TCP/UDP.

## Executar localmente

Requisitos:

- Python 3.13+

Comando:

```bash
python -u server.py
```

Acesse:

- HTTP: `http://localhost`
- UDP: `localhost:4000`

## Executar com Docker

### Build da imagem

```bash
docker build -t home-server-demo:1.0 .
```

### Rodar o container

```bash
docker run --rm -p 80:80/tcp -p 4000:4000/udp home-server-demo:1.0
```

### Usando Docker Compose

```bash
docker compose up --build
```

## Testar UDP

Um exemplo rápido com `nc`:

```bash
printf "ping" | nc -u -w1 localhost 4000
```

O servidor responde com `ECHO: ping`.

## Comportamento

- O servidor HTTP imprime no console os cabeçalhos de cada requisição.
- O servidor UDP exibe o remetente e devolve o conteúdo recebido com prefixo `ECHO:`.

## Notas

- A página HTML embutida em `server.py` contém uma interface visual simples mostrando o status do servidor.
- Este projeto é ideal para testar configuração de rede local, containers e túnel VPN.
