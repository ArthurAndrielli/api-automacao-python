"""API de Automação — FastAPI + IA.

Projeto de portfólio para estágio em back-end Python / Engenharia de IA.
Roda com: uvicorn app.main:app --reload
Docs: http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI, HTTPException

from .ai import analisar
from .schemas import AnaliseResposta, Tarefa, TarefaCreate, TextoAnalise

app = FastAPI(
    title="API de Automação",
    description="CRUD de tarefas + análise de texto com IA. Projeto de portfólio.",
    version="1.0.0",
)

# Armazenamento em memória (simples para o portfólio;
# o próximo passo é trocar por PostgreSQL + SQLAlchemy).
_tarefas: dict[int, Tarefa] = {}
_proximo_id = 1


def _resetar_para_testes() -> None:
    """Usado só pelos testes para começar do zero."""
    global _proximo_id
    _tarefas.clear()
    _proximo_id = 1


@app.get("/")
def raiz():
    return {"status": "ok", "projeto": "API de Automação", "docs": "/docs"}


@app.get("/health")
def health():
    return {"status": "healthy", "tarefas": len(_tarefas)}


@app.get("/tarefas", response_model=list[Tarefa])
def listar_tarefas():
    return list(_tarefas.values())


@app.post("/tarefas", response_model=Tarefa, status_code=201)
def criar_tarefa(dados: TarefaCreate):
    global _proximo_id
    tarefa = Tarefa(id=_proximo_id, **dados.model_dump())
    _tarefas[_proximo_id] = tarefa
    _proximo_id += 1
    return tarefa


@app.get("/tarefas/{tarefa_id}", response_model=Tarefa)
def buscar_tarefa(tarefa_id: int):
    tarefa = _tarefas.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa


@app.patch("/tarefas/{tarefa_id}/concluir", response_model=Tarefa)
def concluir_tarefa(tarefa_id: int):
    tarefa = _tarefas.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    tarefa.concluida = True
    return tarefa


@app.delete("/tarefas/{tarefa_id}", status_code=204)
def excluir_tarefa(tarefa_id: int):
    if tarefa_id not in _tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    del _tarefas[tarefa_id]
    return None


@app.get("/tarefas/resumo/geral")
def resumo_geral():
    total = len(_tarefas)
    concluidas = sum(1 for t in _tarefas.values() if t.concluida)
    pendentes = total - concluidas
    return {
        "total": total,
        "concluidas": concluidas,
        "pendentes": pendentes,
        "resumo": f"Você tem {pendentes} tarefa(s) pendente(s) de {total} no total.",
    }


@app.post("/ia/analisar", response_model=AnaliseResposta)
def analisar_texto(dados: TextoAnalise):
    return analisar(dados.texto)
