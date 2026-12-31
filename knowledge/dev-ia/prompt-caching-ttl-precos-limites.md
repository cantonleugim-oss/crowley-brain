---
fontes:
  - https://github.com/anthropics/claude-cookbooks | 6456e20168a6041444f | MIT | 2026-12-31
---

# Prompt caching: TTL, preço, breakpoints e tamanho mínimo

O TTL padrão é de 5 minutos, renovado a cada hit; há TTL de 1 hora a 2x o preço base de input. Escrita em cache custa 1.25x o input base; leitura, 0.1x ou menos, conforme o modelo. São até 4 breakpoints explícitos por requisição, e o caching automático (`cache_control` no nível superior) usa um deles. O tamanho mínimo cacheável depende do modelo (ex.: 512 tokens no Claude Opus 5.5). Prefixos menores são processados normalmente, mas não entram no cache: não espere erro, verifique os campos de uso.

Termos: prompt caching, cache_control, TTL, breakpoint, custo, cache mínimo

## Fontes

- anthropics/claude-cookbooks `misc/prompt_caching.ipynb#L617`: "**Cache TTL:** 5 minutes by default (refreshed on each hit). A 1-hour TTL is available at 2x base input price."
- anthropics/claude-cookbooks `misc/prompt_caching.ipynb#L618`: "Cache writes cost 1.25x base input price. Cache reads cost 0.1x base input price or less, depending on the model."
- anthropics/claude-cookbooks `misc/prompt_caching.ipynb#L619`: "Up to 4 explicit breakpoints per request. Automatic caching uses one slot."
- anthropics/claude-cookbooks `misc/prompt_caching.ipynb#L616`: "model-dependent (for example, 512 tokens on Claude Opus 5.5)"
- anthropics/claude-cookbooks `misc/prompt_caching.ipynb#L616`: "Shorter prefixes are processed normally but not cached."
