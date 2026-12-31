---
fontes:
  - https://github.com/promptfoo/promptfoo | bf22ee9a08e8c25be5e | MIT | 2026-12-31
---

# promptfoo: duas camadas de retry

Há duas camadas de retry. O scheduler repete `callApi()` até 3 vezes, com backoff base de 1 segundo. A camada HTTP faz 4 retries por padrão. `maxRetries` no provider vale para ambas, e `0` desativa os retries do scheduler. Erros HTTP 500 só são repetidos na camada HTTP se `PROMPTFOO_RETRY_5XX` for ligado (padrão `false`). Ao atingir um rate limit, a concorrência cai 50% e volta a subir gradualmente; o header `retry-after` é respeitado.

Termos: rate limit, 429, retry, maxRetries, backoff, concorrência

## Fontes

- promptfoo/promptfoo `site/docs/configuration/rate-limits.md#L99`: "Retries `callApi()` with 1-second base backoff, up to 3 times by default."
- promptfoo/promptfoo `site/docs/configuration/rate-limits.md#L99`: "the scheduler uses that value (including `0` to disable scheduler retries entirely)."
- promptfoo/promptfoo `site/docs/configuration/rate-limits.md#L100`: "Defaults to 4 retries, or the provider's `maxRetries` when set."
- promptfoo/promptfoo `site/docs/configuration/rate-limits.md#L126`: "| `PROMPTFOO_RETRY_5XX`          | Retry on HTTP 500 errors          | false"
- promptfoo/promptfoo `site/docs/configuration/rate-limits.md#L49`: "When a rate limit is hit, concurrency is reduced by 50%"
- promptfoo/promptfoo `site/docs/configuration/rate-limits.md#L17`: "**Header-aware delays**: Respects `retry-after` headers from providers"
