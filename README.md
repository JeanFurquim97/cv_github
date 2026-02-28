# GitHub CV API (FastAPI)

API simples que consulta o GitHub e retorna um "mini-curriculo" em JSON com dados do perfil e lista de repositorios.

## O que esta API faz
1. Recebe um `username` do GitHub.
2. Busca dados do perfil no endpoint oficial do GitHub.
3. Busca os repositorios publicos do usuario.
4. Devolve um JSON consolidado com perfil + repositorios.

## Requisitos
- Python 3.10+

## Como configurar o ambiente (passo a passo)
1. Crie um ambiente virtual:
```bash
python -m venv venv
```
2. Ative o ambiente virtual:
```bash
venv\Scripts\activate
```
3. Instale as dependencias:
```bash
pip install -r requirements.txt
```

## Como executar a API
```bash
uvicorn main:app --reload
```

Ao iniciar, a API ficara disponivel em:
```bash
http://127.0.0.1:8000
```

## Endpoints disponiveis

### Health check
Verifica se a API esta no ar.
```bash
GET /
```

Exemplo:
```bash
http://127.0.0.1:8000/
```

### Endpoint principal
```bash
GET /cv/{username}
```

Exemplo:
```bash
http://127.0.0.1:8000/cv/octocat
```

## Exemplo de resposta (resumido)
```json
{
  "login": "octocat",
  "name": "The Octocat",
  "bio": "...",
  "repositorios": [
    {
      "name": "Hello-World",
      "html_url": "https://github.com/octocat/Hello-World",
      "language": "Ruby",
      "stargazers_count": 1234,
      "forks_count": 100
    }
  ]
}
```

## Estrutura do projeto
- `main.py`: definicao da API, rotas e chamadas ao GitHub.
- `requirements.txt`: dependencias do projeto.
- `.gitignore`: arquivos e pastas ignorados pelo Git.

## Notas
- A API consulta endpoints publicos do GitHub. Se o usuario nao existir, retorna erro 404.
- Em erros de comunicacao com o GitHub, retorna erro 502.

## Deploy no Render
Este projeto ja inclui configuracao basica para o Render.

Arquivos adicionados:
- `render.yaml`: define o servico web, build e start commands.
- `runtime.txt`: fixa a versao do Python.

Start command usado no Render:
```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

Passos resumidos:
1. Suba o projeto para um repositorio Git.
2. No Render, crie um novo Web Service apontando para o repositorio.
3. O Render detecta `render.yaml` automaticamente e usa as configuracoes.
4. Apos o deploy, o health check vai bater no endpoint `/`.
