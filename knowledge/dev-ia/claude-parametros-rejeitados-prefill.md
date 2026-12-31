---
fontes:
  - https://github.com/promptfoo/promptfoo | bf22ee9a08e8c25be5e | MIT | 2026-12-31
---

# Claude recente: prefill, sampling e tool forçada

Modelos Claude 4.6 e posteriores rejeitam prompts terminados em mensagem `assistant`; termine com `user` e use structured outputs ou instrução de sistema para controlar o formato.

- Opus 5: rejeita `temperature`, `top_p` e `top_k` com erro 400.
- Opus 5.5 e Sonnet 5.5: rejeitam esses parâmetros de sampling e tool use forçado (`any`/`tool`).
- Opus 5.6 e Sonnet 5.6: o promptfoo omite sampling e tool forçada.
- Haiku 5.5: aceita tool forçada; o promptfoo omite sampling.

Como o promptfoo ajusta essas requisições, o eval pode não executar exatamente o que a config declara. Ao comparar modelos, confira a configuração efetiva.

Termos: prefill, temperature, sampling, tool_choice, adaptive thinking, API migration, migração

## Fontes

- promptfoo/promptfoo `site/docs/providers/anthropic.md#L125`: "Claude 4.6 and later models reject prompts ending with an `assistant` message. End"
- promptfoo/promptfoo `site/docs/providers/anthropic.md#L635`: "`temperature`, `top_p`, and `top_k` with a 400; promptfoo omits all three from every"
- promptfoo/promptfoo `site/docs/providers/anthropic.md#L606`: "**Forced tool use and sampling controls are rejected.** Promptfoo omits `tool_choice` values"
- promptfoo/promptfoo `site/docs/providers/anthropic.md#L683`: "**Forced tool use is rejected.** Promptfoo omits `tool_choice` values of type `any` or"
- promptfoo/promptfoo `site/docs/providers/anthropic.md#L685`: "**Sampling controls and manual budgets are rejected**, as on Sonnet 5. Promptfoo omits"
- promptfoo/promptfoo `site/docs/providers/anthropic.md#L592`: "omits `disabled`, `between_tools`, sampling controls and forced tool choices."
- promptfoo/promptfoo `site/docs/providers/anthropic.md#L659`: "Unlike Opus 5.5 and Sonnet 5.5, it accepts forced `tool_choice`."
