---
fontes:
  - https://github.com/anthropics/claude-agent-sdk-python | 6194733ee06e0a032d1 | MIT | 2026-12-31
pendencia: "citação não confere"
---

# Hooks no SDK: falha não bloqueia por padrão

Em `HookMatcher`, `timeout` é dado em segundos (padrão: 60). Com `on_failure` não definido ou `"continue"`, uma falha do callback conta como ausência de decisão. Com `"block"`, bloqueiam a ação: exceção, retorno `None` ou valor rejeitado pelo CLI (como `permissionDecision` "Deny"). Por isso, um callback sem opinião deve retornar `{}`. `Stop`, `SubagentStop`, `TaskCompleted` e `TeammateIdle` ignoram a opção.

Termos: HookMatcher, on_failure, block, timeout, hooks, falha de hook, fail closed, PreToolUse

## Fontes

- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L901`: "# Timeout in seconds for all hooks in this matcher (default: 60)"
- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L910`: "# before can_use_tool answers. Unset or "continue" counts a failure as no"
- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#LNone`: "# raises, returns None (a path with no return), or returns a"
- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L907`: "# action, so a callback with no opinion must return {}. Unrecognized keys"
- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L908`: "# are not a failure. Stop, SubagentStop, TaskCompleted and TeammateIdle"
