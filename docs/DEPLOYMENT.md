# Guia de Implantação

Este guia explica como implantar o projeto `gerador-senhas` em servidores Linux e Windows. Ele cobre preparação do ambiente, criação de ambiente virtual, instalação de dependências, execução do servidor e sugestões de produção.

## Requisitos básicos

- Python 3.13.13 instalado no servidor
- `pip` disponível
- Conexão SSH ou acesso local ao servidor
- Permissões para criar arquivos e pastas no diretório do projeto

---

## 1. Preparar o servidor

### 1.1 Linux

1. Atualize os pacotes do sistema:

```bash
sudo apt update && sudo apt upgrade -y
```

2. Instale o Python 3.13 e ferramentas básicas se não estiverem presentes:

```bash
sudo apt install -y python3.13 python3.13-venv python3.13-distutils curl git
```

3. Verifique a versão instalada:

```bash
python3.13 --version
```

### 1.2 Windows

1. Instale o Python 3.13.13 usando o instalador oficial do Python.
2. Marque a opção para adicionar o Python ao PATH durante a instalação.
3. Valide a instalação:

```powershell
python --version
```

4. Se desejar usar um servidor Windows com PowerShell, mantenha as permissões de script sob controle:

```powershell
Get-ExecutionPolicy -List
```

---

## 2. Obter o código

Clone o repositório no servidor:

```bash
git clone https://github.com/seu-usuario/gerador-senhas.git
cd gerador-senhas
```

Substitua `seu-usuario` pelo nome de usuário correto do GitHub.

---

## 3. Criar e ativar ambiente virtual

### 3.1 Linux

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

### 3.2 Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> Se o PowerShell bloquear a execução do script, utilize:
>
> ```powershell
> powershell -ExecutionPolicy Bypass -File .\scripts\run_server.ps1
> ```

---

## 4. Instalar dependências

Com o ambiente virtual ativado:

```bash
pip install -r requirements.txt
```

Isso garante que o FastAPI e o Uvicorn estejam instalados corretamente.

> Mantenha um `.gitignore` atualizado para não enviar arquivos locais, caches, credenciais ou arquivos temporários ao repositório Git.

---

## 5. Executar a aplicação

### 5.1 Linux

```bash
./scripts/run_server.sh
```

ou

```bash
python3.13 -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### 5.2 Windows

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run_server.ps1
```

ou

```powershell
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

#### Acesso local

A documentação Swagger ficará disponível em:

- `http://127.0.0.1:8000/docs`

---

## 6. Containerização

Este projeto já inclui um `Dockerfile` e um `docker-compose.yml` para implantação em contêiner.

### 6.1 Docker

Construa a imagem:

```bash
docker build -t gerador-senhas .
```

Execute o contêiner:

```bash
docker run --rm -p 8000:8000 gerador-senhas
```

### 6.2 Docker Compose

Suba o serviço com o Compose:

```bash
docker compose up --build
```

O serviço ficará disponível em `http://127.0.0.1:8000`.

---

## 7. Execução em produção

Para um ambiente de produção, recomenda-se não usar `--reload` e executar o Uvicorn diretamente, ou usar um gerenciador de processos como `systemd` no Linux.

### 6.1 Configuração mínima de produção (Linux)

```bash
python3.13 -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 6.2 Usando `systemd` no Linux

1. Crie o arquivo de serviço `/etc/systemd/system/gerador-senhas.service` com o conteúdo:

```ini
[Unit]
Description=Gerador de Senhas FastAPI
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/caminho/para/gerador-senhas
Environment="PATH=/caminho/para/gerador-senhas/.venv/bin"
ExecStart=/caminho/para/gerador-senhas/.venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

2. Ative e inicie o serviço:

```bash
sudo systemctl daemon-reload
sudo systemctl enable gerador-senhas
sudo systemctl start gerador-senhas
```

3. Verifique o status:

```bash
sudo systemctl status gerador-senhas
```

---

## 7. Considerações de segurança

- Não exponha a API diretamente sem reverso proxy ou firewall.
- Em produção, use HTTPS por trás de Nginx ou Apache.
- Considere implementar autenticação e limitação de taxa antes de expor publicamente.
- Mantenha o Python e dependências atualizados.

---

## 8. Dicas adicionais

- Use `screen` ou `tmux` no Linux para manter o servidor rodando em outra sessão.
- Verifique se a porta `8000` está liberada no firewall.
- Para Linux, se usar Nginx, configure-o como proxy reverso para `127.0.0.1:8000`.

---

## 9. Desdobramentos futuros

- Configurar CI/CD no GitHub Actions
- Adicionar monitoramento com Prometheus e/ou Grafana
- Implementar autenticação com JWT ou API Keys
