# Gerador de Senhas

Projeto em Python 3.13.13 com FastAPI para criar uma API de geração de senhas seguras em português. A interface do Swagger fica disponível automaticamente em `/docs` quando o servidor estiver em execução.

## Objetivo

O objetivo deste projeto é oferecer um serviço de API simples, confiável e bem documentado para gerar diferentes tipos de senhas, incluindo senhas aleatórias, alfanuméricas, complexas, hexadecimal e PINs.

## Compatibilidade

O projeto foi pensado para rodar em ambientes Windows e Linux. Ele usa Python 3.13.13, FastAPI e Uvicorn, e inclui scripts de execução específicos para cada plataforma.

## Pré-requisitos

- Python 3.13.13 instalado
- `pip` disponível
- Acesso ao terminal PowerShell no Windows ou shell no Linux

## Instalação

### Passo 1: Clone o repositório

```bash
git clone https://github.com/seu-usuario/gerador-senhas.git
cd gerador-senhas
```

### Passo 2: Crie o ambiente virtual

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

> Se o comando `python3.13` não estiver disponível no Linux, use `python3` ou o alias configurado para a instalação 3.13.

### Passo 3: Instale as dependências

```bash
pip install -r requirements.txt
```

> Recomenda-se manter um arquivo `.gitignore` atualizado para evitar o envio de arquivos locais, caches, credenciais e arquivos temporários para o repositório Git.

## Execução

### Em Windows

Recomendado (sem política de execução de script):

```powershell
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Se quiser usar o script PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\run_server.ps1
```

Se ocorrer o erro de execução de script, altere a política apenas para o usuário atual:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned -Force
```

### Em Linux

```bash
./scripts/run_server.sh
```

Ou diretamente:

```bash
python3.13 -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

## Containerização

### Usando Docker

Construa a imagem e inicie o contêiner:

```bash
docker build -t gerador-senhas .
```

```bash
docker run --rm -p 8000:8000 gerador-senhas
```

### Usando Docker Compose

```bash
docker compose up --build
```

A API ficará disponível em `http://127.0.0.1:8000`.

## Acesso à documentação

Abra o navegador em:

- `http://127.0.0.1:8000/docs`

A documentação Swagger mostra todas as rotas, parâmetros e respostas de forma interativa.

## Rotas disponíveis

- `GET /` - validação rápida da API
- `GET /senha/aleatoria` - gera senha aleatória com letras, números e símbolos
- `GET /senha/alfanumerica` - gera senha com letras e números
- `GET /senha/complexa` - gera senha com letras maiúsculas, minúsculas, dígitos e símbolos
- `GET /senha/hexadecimal` - gera senha no formato hexadecimal
- `GET /senha/pin` - gera PIN numérico seguro
- `GET /senha/gerar` - gera senha a partir do tipo escolhido

## Exemplos de uso

### Windows

```powershell
curl "http://127.0.0.1:8000/senha/aleatoria?comprimento=20"
```

### Linux

```bash
curl "http://127.0.0.1:8000/senha/complexa?comprimento=16"
```

### Exemplo de PIN

```bash
curl "http://127.0.0.1:8000/senha/pin?digitos=6"
```

## Limitações

- A API gera senhas em memória e não armazena resultados.
- Não há autenticação implementada neste MVP.
- O serviço não faz gestão de usuários nem persistência de histórico.
- O projeto não inclui um servidor de produção completo nem balanceamento de carga.

## Próximos passos

- Adicionar autenticação e controle de acesso
- Incluir métricas e monitoramento
- Criar testes de integração adicional
- Configurar CI/CD e pipelines de contêiner
- Publicar no GitHub com documentação de deploy adicional
