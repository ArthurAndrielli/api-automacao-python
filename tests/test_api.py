"""Testes automatizados da API."""

from fastapi.testclient import TestClient

from app.main import _resetar_para_testes, app

client = TestClient(app)


def setup_function():
    _resetar_para_testes()


def test_health():
    resposta = client.get("/health")
    assert resposta.status_code == 200
    assert resposta.json()["status"] == "healthy"


def test_criar_e_listar_tarefa():
    resposta = client.post(
        "/tarefas",
        json={"titulo": "Estudar FastAPI", "descricao": "Fazer o CRUD", "prioridade": "alta"},
    )
    assert resposta.status_code == 201
    assert resposta.json()["titulo"] == "Estudar FastAPI"
    assert resposta.json()["concluida"] is False

    lista = client.get("/tarefas")
    assert len(lista.json()) == 1


def test_concluir_tarefa():
    criada = client.post("/tarefas", json={"titulo": "Teste"}).json()
    resposta = client.patch(f"/tarefas/{criada['id']}/concluir")
    assert resposta.status_code == 200
    assert resposta.json()["concluida"] is True


def test_tarefa_inexistente_retorna_404():
    assert client.get("/tarefas/999").status_code == 404


def test_resumo_geral():
    client.post("/tarefas", json={"titulo": "A"})
    client.post("/tarefas", json={"titulo": "B"})
    resumo = client.get("/tarefas/resumo/geral").json()
    assert resumo["total"] == 2
    assert resumo["pendentes"] == 2


def test_analisar_texto_modo_local():
    resposta = client.post(
        "/ia/analisar",
        json={"texto": "Preciso automatizar o relatório semanal com Python"},
    )
    assert resposta.status_code == 200
    dados = resposta.json()
    assert dados["modo"] == "local"
    assert dados["palavras"] == 7
    assert "python" in dados["palavras_chave"]
