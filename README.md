# API de Automação em Python — FastAPI + IA

Projeto de portfólio de **Arthur Afonso Andrielli** para vagas de estágio em back-end Python e Engenharia de IA.

Uma API REST feita com **FastAPI** que gerencia tarefas e mostra, na prática, os conceitos que as vagas pedem: **Python, APIs REST, FastAPI, Pydantic, SQL, Git e integração com IA**.

## O que a API faz

- **CRUD de tarefas** — criar, listar, buscar, concluir e excluir tarefas
- **Resumo automático** — endpoint que resume as tarefas pendentes e concluídas
- **Análise de texto com IA** — endpoint que analisa um texto e devolve palavras-chave, tamanho e uma classificação simples. Funciona sem chave de API (modo local) e, se houver `OPENAI_API_KEY`, usa a OpenAI para gerar o resumo
- **Testes automatizados** — testes com `pytest` + `TestClient`
- **Documentação automática** — Swagger UI gerada pelo FastAPI

## Tecnologias

- Python 3.12
- FastAPI
- Pydantic
- Uvicorn
- Pytest + HTTPX (testes)
- SQLite em memória para o exemplo (fácil de trocar por PostgreSQL)

## Como rodar

```bash
# 1. Criar o ambiente virtual
python -m venv .venv
source .venv/bin/activate  # no Windows: .venv\Scripts\activate

# 2. Instalar as dependências
pip install -r requirements.txt

# 3. Rodar a API
uvicorn app.main:app --reload

# 4. Abrir no navegador
# http://127.0.0.1:8000/docs
```

## Endpoints principais

| Método | Rota | O que faz |
|--------|------|-----------|
| GET | `/` | Status da API |
| GET | `/health` | Health check |
| GET | `/tarefas` | Lista todas as tarefas |
| POST | `/tarefas` | Cria uma tarefa |
| GET | `/tarefas/{id}` | Busca uma tarefa |
| PATCH | `/tarefas/{id}/concluir` | Marca como concluída |
| DELETE | `/tarefas/{id}` | Exclui uma tarefa |
| GET | `/tarefas/resumo/geral` | Resumo das tarefas |
| POST | `/ia/analisar` | Analisa um texto |

### Exemplo — criar uma tarefa

```bash
curl -X POST http://127.0.0.1:8000/tarefas \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Estudar FastAPI", "descricao": "Fazer o CRUD de tarefas", "prioridade": "alta"}'
```

### Exemplo — analisar um texto

```bash
curl -X POST http://127.0.0.1:8000/ia/analisar \
  -H "Content-Type: application/json" \
  -d '{"texto": "Preciso automatizar o relatório semanal com Python e enviar por e-mail"}'
```

## Rodar os testes

```bash
pytest -v
```

## Como subir no GitHub

```bash
git init
git add .
git commit -m "feat: API de automação com FastAPI e análise de texto com IA"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/api-automacao-python.git
git push -u origin main
```

Depois, coloque o link do repositório no currículo e no LinkedIn.

## Próximos passos

- [ ] Trocar o armazenamento em memória por PostgreSQL com SQLAlchemy
- [ ] Adicionar autenticação com JWT
- [ ] Adicionar testes de integração com banco real
- [ ] Deploy no Render / Railway

---

Feito por Arthur Afonso Andrielli — estudante de Análise e Desenvolvimento de Sistemas (4/5).
