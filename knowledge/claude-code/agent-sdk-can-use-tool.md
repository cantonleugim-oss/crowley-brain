---
fontes:
  - https://github.com/anthropics/claude-agent-sdk-python | 6194733ee06e0a032d1 | MIT | 2026-12-31
---

# can_use_tool não vê todas as chamadas

`can_use_tool` só é chamado quando as regras de permissão resultam em "ask". Chamadas já liberadas por `allowed_tools`, por `permission_mode` (como `acceptEdits` ou `bypassPermissions`) ou por `permissions.allow` não passam por ele. Para observar ou barrar toda chamada, use um hook `PreToolUse`; se esse hook retornar allow, o callback também é pulado. Note ainda que `allowed_tools` apenas autoaprova: para restringir quais ferramentas existem, use `tools`.

Termos: can_use_tool, allowed_tools, PreToolUse, permission_mode, bypassPermissions, permissões, tools, callback

## Fontes

- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L2797`: "Invoked when the CLI's permission rules evaluate to "ask" for a tool call —"
- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L2799`: "invoked for tool calls already permitted by ``allowed_tools``,"
- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L2807`: "To observe or gate *every* tool call regardless of permission rules, use a"
- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L2809`: "hook returning an *allow* decision also skips this callback."
- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L2622`: "To restrict which tools are available at all, use ``tools``."
