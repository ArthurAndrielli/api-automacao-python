"""Análise de texto com IA.

Funciona em dois modos:
- local (padrão): sem depender de chave externa, extrai palavras-chave
  e classifica o texto com regras simples. Serve para demonstrar o
  fluxo completo sem custo.
- openai: se a variável OPENAI_API_KEY estiver definida, usa a API da
  OpenAI para gerar o resumo. A dependência é opcional e importada
  só quando necessário.
"""

import os
import re
from collections import Counter

from .schemas import AnaliseResposta

# Palavras muito comuns em português que não ajudam como palavra-chave.
STOPWORDS = {
    "de", "do", "da", "dos", "das", "em", "um", "uma", "uns", "umas",
    "o", "a", "os", "as", "e", "ou", "para", "com", "por", "que",
    "se", "na", "no", "nas", "nos", "ao", "aos", "é", "são", "ser",
    "preciso", "quero", "fazer", "isso", "esse", "essa", "meu", "minha",
}


def _palavras_chave(texto: str, limite: int = 5) -> list[str]:
    palavras = re.findall(r"[a-zà-ú]{3,}", texto.lower())
    relevantes = [p for p in palavras if p not in STOPWORDS]
    return [palavra for palavra, _ in Counter(relevantes).most_common(limite)]


def _classificar(texto: str) -> str:
    texto_lower = texto.lower()
    if any(p in texto_lower for p in ["automatizar", "automação", "script", "api", "python", "código"]):
        return "automacao / desenvolvimento"
    if any(p in texto_lower for p in ["relatório", "reunião", "email", "e-mail", "enviar"]):
        return "rotina / comunicação"
    if any(p in texto_lower for p in ["estudar", "aprender", "curso", "prova"]):
        return "estudo"
    return "geral"


def analisar_local(texto: str) -> AnaliseResposta:
    palavras = texto.split()
    chaves = _palavras_chave(texto)
    return AnaliseResposta(
        palavras=len(palavras),
        caracteres=len(texto),
        palavras_chave=chaves,
        classificacao=_classificar(texto),
        resumo=f"Texto com {len(palavras)} palavras. Tema principal: {_classificar(texto)}. "
        f"Palavras-chave: {', '.join(chaves) if chaves else 'nenhuma identificada'}.",
        modo="local",
    )


def analisar(texto: str) -> AnaliseResposta:
    """Ponto de entrada: tenta OpenAI se houver chave, senão usa o modo local."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return analisar_local(texto)

    try:
        from openai import OpenAI

        client = OpenAI(api_key=api_key)
        resposta = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Resuma o texto em uma frase curta, em português."},
                {"role": "user", "content": texto},
            ],
            max_tokens=80,
        )
        base = analisar_local(texto)
        base.resumo = resposta.choices[0].message.content or base.resumo
        base.modo = "openai"
        return base
    except Exception:
        # Se a chamada falhar (sem internet, chave inválida...),
        # a API continua funcionando no modo local.
        return analisar_local(texto)
