"""Modelos Pydantic: validação dos dados que entram e saem da API."""

from enum import Enum

from pydantic import BaseModel, Field


class Prioridade(str, Enum):
    BAIXA = "baixa"
    MEDIA = "media"
    ALTA = "alta"


class TarefaCreate(BaseModel):
    titulo: str = Field(..., min_length=1, max_length=120)
    descricao: str = Field(default="", max_length=500)
    prioridade: Prioridade = Prioridade.MEDIA


class Tarefa(TarefaCreate):
    id: int
    concluida: bool = False


class TextoAnalise(BaseModel):
    texto: str = Field(..., min_length=1, max_length=2000)


class AnaliseResposta(BaseModel):
    palavras: int
    caracteres: int
    palavras_chave: list[str]
    classificacao: str
    resumo: str
    modo: str  # "local" ou "openai"
