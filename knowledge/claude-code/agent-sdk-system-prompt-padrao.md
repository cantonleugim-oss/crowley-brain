---
fontes:
  - https://github.com/anthropics/claude-agent-sdk-python | 6194733ee06e0a032d1 | MIT | 2026-12-31
---

# Agent SDK: o prompt do Claude Code não vem por padrão

Desde a 0.1.0 do Claude Agent SDK (Python), o system prompt do Claude Code não é mais incluído por padrão. Para usá-lo, passe `system_prompt={"type": "preset", "preset": "claude_code"}`. Na mesma versão, `ClaudeCodeOptions` passou a se chamar `ClaudeAgentOptions`, e `custom_system_prompt` e `append_system_prompt` foram unificados em `system_prompt`. Para acrescentar instruções ao preset, use a chave `append`.

Termos: system_prompt, preset claude_code, ClaudeAgentOptions, ClaudeCodeOptions, prompt de sistema, migração, breaking change

## Fontes

- anthropics/claude-agent-sdk-python `CHANGELOG.md#L1539`: "**No default system prompt**: The Claude Code system prompt is no longer included by default"
- anthropics/claude-agent-sdk-python `CHANGELOG.md#L1524`: "**ClaudeCodeOptions renamed to ClaudeAgentOptions**"
- anthropics/claude-agent-sdk-python `CHANGELOG.md#L1538`: "fields have been merged into a single `system_prompt` field"
- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L2637`: "- ``{"type": "preset", "preset": "claude_code", "append": "..."}`` — Default"
