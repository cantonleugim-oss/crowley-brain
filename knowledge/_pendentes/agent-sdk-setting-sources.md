---
fontes:
  - https://github.com/anthropics/claude-agent-sdk-python | 6194733ee06e0a032d1 | MIT | 2026-12-31
pendencia: "Omite que `setting_sources=[]` só funciona na 0.1.60 ou posterior; antes era descartado em silêncio e carregava tudo, risco com cwd não confiável (CHANGELOG 959 e 1546)."
---

# setting_sources: None carrega tudo

Em `ClaudeAgentOptions`, `setting_sources=None` carrega todas as fontes de configuração (`user`, `project`, `local`), como o CLI. Para desativar as configurações do sistema de arquivos, passe `[]`, por exemplo quando o `cwd` não é confiável, pois settings de projeto podem executar hooks. Para carregar arquivos `CLAUDE.md`, a lista precisa incluir `"project"`. Cuidado com memória antiga: o isolamento por padrão da 0.1.0 valeu só até a 0.1.53.

Termos: setting_sources, settings.json, CLAUDE.md, isolation mode, isolamento, hooks, configurações, untrusted cwd

## Fontes

- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L2974`: "When ``None``, all sources are loaded (matches CLI defaults). Pass ``[]``"
- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L2976`: "``cwd`` may be untrusted: project settings can run hooks. Must include"
- anthropics/claude-agent-sdk-python `src/claude_agent_sdk/types.py#L2977`: "``"project"`` to load CLAUDE.md files."
- anthropics/claude-agent-sdk-python `CHANGELOG.md#L1546`: "Since 0.1.53, filesystem settings load unless you opt out; use `setting_sources=[]`"
