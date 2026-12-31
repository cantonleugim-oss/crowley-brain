---
fontes:
  - https://github.com/anthropics/claude-cookbooks | 6456e20168a6041444f | MIT | 2026-12-31
---

# Descoberta dinâmica de tools sem invalidar o cache

No padrão com `describe_tool`, quando o Claude pede uma ferramenta, devolva um `tool_reference` e adicione a tool a `active_tools` com `defer_loading=True`. Esse parâmetro é essencial: mantém a definição fora do prefixo cacheado do prompt e evita invalidar o cache quando ferramentas são descobertas. A cada `tool_reference` na conversa, a definição completa é carregada no contexto naquele ponto.

Termos: tool search, defer_loading, tool_reference, cache invalidation, descoberta de ferramentas

## Fontes

- anthropics/claude-cookbooks `tool_use/tool_search_alternate_approaches.ipynb#L231`: "return a `tool_reference` AND add the tool to `active_tools` with `defer_loading=True`"
- anthropics/claude-cookbooks `tool_use/tool_search_alternate_approaches.ipynb#L232`: "it keeps the tool definition out of the cached prompt prefix, avoiding cache invalidation when tools are discovered"
- anthropics/claude-cookbooks `tool_use/tool_search_alternate_approaches.ipynb#L234`: "the full tool definition is loaded into Claude's context at that point in the conversation."
