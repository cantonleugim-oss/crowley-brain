---
fontes:
  - https://github.com/anthropics/claude-cookbooks | 6456e20168a6041444f | MIT | 2026-12-31
  - https://github.com/promptfoo/promptfoo | bf22ee9a08e8c25be5e | MIT | 2026-12-31
---

# Forçar uma tool não garante chamada única

`tool_choice` do tipo `tool` garante que a ferramenta nomeada seja chamada, mas não impede o Claude de chamar outras no mesmo turno. Se você precisa de exatamente uma chamada, passe também `disable_parallel_tool_use=True` dentro de `tool_choice`. Parsers que assumem um único bloco de tool use podem falhar sem isso. Lembre que alguns modelos rejeitam tool use forçado (`any` ou `tool`); confira o modelo antes.

Termos: tool_choice, disable_parallel_tool_use, forced tool, parallel calls, chamada única

## Fontes

- anthropics/claude-cookbooks `tool_use/tool_choice.ipynb#L489`: "Forcing a tool guarantees that the named tool is called, but it does not stop Claude from calling *other* tools in the same turn"
- anthropics/claude-cookbooks `tool_use/tool_choice.ipynb#L489`: "If you need exactly one tool call, pass `disable_parallel_tool_use=True` inside `tool_choice` as well."
- promptfoo/promptfoo `site/docs/providers/anthropic.md#L606`: "**Forced tool use and sampling controls are rejected.** Promptfoo omits `tool_choice` values"
