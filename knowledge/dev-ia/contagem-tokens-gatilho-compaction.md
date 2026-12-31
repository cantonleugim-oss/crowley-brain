---
fontes:
  - https://github.com/anthropics/claude-cookbooks | 6456e20168a6041444f | MIT | 2026-12-31
---

# Gatilho de compaction: conte os tokens certos

Um gatilho baseado só em `usage.input_tokens` pode errar. Com prompt caching ativo, a maior parte do histórico aparece em `cache_read_input_tokens`. Loops de ferramentas server-side (web search, code execution) reportam várias `usage.iterations` por turno. Some os contadores que refletem o tamanho real do histórico no seu fluxo, ou o gatilho dispara tarde ou cedo demais. O turno de compactação em si reporta o uso em `usage.iterations`, não nos contadores de topo, o que afeta também o cálculo de custo.

Termos: input_tokens, cache_read_input_tokens, usage.iterations, token counting, gatilho, contagem de tokens

## Fontes

- anthropics/claude-cookbooks `tool_use/automatic-context-compaction.ipynb#L1326`: "With prompt caching enabled most of the history shows up under `cache_read_input_tokens` instead"
- anthropics/claude-cookbooks `tool_use/automatic-context-compaction.ipynb#L1326`: "server-side tool loops (web search, code execution) report several `usage.iterations` per turn."
- anthropics/claude-cookbooks `tool_use/automatic-context-compaction.ipynb#L1326`: "or the trigger fires too late or too early."
- anthropics/claude-cookbooks `tool_use/automatic-context-compaction.ipynb#L471`: "Its token usage is reported under `usage.iterations` rather than the top-level counters"
