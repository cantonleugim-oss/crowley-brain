---
fontes:
  - https://github.com/promptfoo/promptfoo | bf22ee9a08e8c25be5e | MIT | 2026-12-31
---

# promptfoo: cache pode reproduzir respostas antigas

As entradas de cache expiram por padrão em 14 dias (`PROMPTFOO_CACHE_TTL`, em segundos). Com `--repeat` maior que 1, cada índice de repetição tem seu próprio namespace: as saídas diferem entre repetições, mas rodar o mesmo eval de novo pode reaproveitá-las. Para medir variabilidade com chamadas novas em toda execução, combine `--no-cache` com `--repeat`. Respostas de erro não são cacheadas, para permitir novas tentativas.

Termos: cache, repeat, no-cache, TTL, variance, reprodutibilidade

## Fontes

- promptfoo/promptfoo `site/docs/configuration/caching.md#L94`: "| PROMPTFOO_CACHE_TTL     | Time to live for cache entries in seconds | 14 days"
- promptfoo/promptfoo `site/docs/configuration/caching.md#L52`: "each repeat index uses a separate cache namespace. Re-running the same eval can reuse those per-repeat cached responses"
- promptfoo/promptfoo `site/docs/configuration/caching.md#L62`: "Use `--no-cache` with `--repeat` when you want every run to make fresh LLM calls instead of replaying each repeat index from cache."
- promptfoo/promptfoo `site/docs/configuration/caching.md#L51`: "Error responses are not cached to allow for retry attempts"
