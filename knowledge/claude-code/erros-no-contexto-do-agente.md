---
fontes:
  - https://github.com/humanlayer/12-factor-agents | d20c728368bf9c189d6 | Apache-2.0 (código), CC-BY-SA-4.0 (texto) | 2026-12-31
---

# Erros no contexto: recuperar sem entrar em loop

Ideia do 12-factor-agents: devolver o erro de uma ferramenta ao contexto permite que o modelo se corrija na tentativa seguinte. Sem limite, porém, o agente pode repetir o mesmo erro. Vale contar falhas consecutivas (o texto sugere cerca de 3 por ferramenta), reescrever ou remover eventos do contexto e, no limite, chamar uma pessoa. A principal prevenção citada é usar agentes pequenos e focados, com 3 a 10 passos, talvez 20.

Termos: 12-factor agents, compact errors, context window, retry, small focused agents, erros, agentes pequenos, escalonamento

## Fontes

- humanlayer/12-factor-agents `content/factor-09-compact-errors.md#L31`
- humanlayer/12-factor-agents `content/factor-09-compact-errors.md#L79`
- humanlayer/12-factor-agents `content/factor-09-compact-errors.md#L81`
- humanlayer/12-factor-agents `content/factor-09-compact-errors.md#L62`
- humanlayer/12-factor-agents `content/factor-09-compact-errors.md#L83`
- humanlayer/12-factor-agents `content/factor-10-small-focused-agents.md#L9`
