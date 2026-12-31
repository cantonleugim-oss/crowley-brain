---
fontes:
  - https://github.com/anthropics/claude-cookbooks | 6456e20168a6041444f | MIT | 2026-12-31
---

# Compaction no tool runner: agendada, não imediata

`runner.compact_before_next_turn()` apenas agenda a compactação: o runner termina as tool calls do turno atual e só então pede o resumo. Use `betas=["compact-2026-09-04"]`. O bloco `compaction` substitui o histórico e deve ser reenviado primeiro e sem modificações. Para um gatilho fixo por tokens (50k ou mais), há a alternativa server-side via `context_management`. O runner se recusa a combinar esse edit com `compact_before_next_turn()`: escolha uma abordagem por runner.

Termos: compaction, compact_before_next_turn, tool runner, context management, compactação de contexto

## Fontes

- anthropics/claude-cookbooks `tool_use/automatic-context-compaction.ipynb#L469`: "The call only *schedules* the compaction: the runner finishes the current turn's tool calls first, then requests the summary."
- anthropics/claude-cookbooks `tool_use/automatic-context-compaction.ipynb#L709`: "compact-2026-09-04"
- anthropics/claude-cookbooks `tool_use/automatic-context-compaction.ipynb#L893`: "which must be sent back first and unmodified"
- anthropics/claude-cookbooks `tool_use/automatic-context-compaction.ipynb#L51`: "compacts on its own once input tokens cross a trigger you set (50k tokens or more)"
- anthropics/claude-cookbooks `tool_use/automatic-context-compaction.ipynb#L937`: "The runner refuses to combine that edit with `compact_before_next_turn()`, so pick one approach per runner."
