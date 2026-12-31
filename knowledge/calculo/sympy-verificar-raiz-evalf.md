---
fontes:
  - https://github.com/sympy/sympy | 69d083155e531b0034d | BSD-3-Clause | 2026-12-31
---

# Verificar raiz numérica com evalf(subs=...), não subs

Para conferir uma raiz numérica, substitua com `f.evalf(subs={x: x_value})`, não com `f.subs(x, x_value)`: `subs` pode dar resultado incorreto por erros de precisão. No exemplo de `cos(x) - x`, `evalf` mostra um resíduo de cerca de `-5.1e-17`, enquanto `subs` devolve `0`. A raiz numérica não é exata, então o critério de verificação deve aceitar um resíduo pequeno diferente de zero em vez de exigir zero exato.

Termos: evalf subs residual precision verification resíduo precisão verificação

## Fontes

- sympy/sympy `doc/src/guides/solving/solve-numerically.md#L155`: "value is not an exact root because substituting it back into the expression"
- sympy/sympy `doc/src/guides/solving/solve-numerically.md#L164`: ">>> f.evalf(subs={x: x_value})"
- sympy/sympy `doc/src/guides/solving/solve-numerically.md#L165`: "-5.12757857962640e-17"
- sympy/sympy `doc/src/guides/solving/solve-numerically.md#L168`: "Using [`subs`](sympy.core.basic.Basic.subs) can give an incorrect result due to"
- sympy/sympy `doc/src/guides/solving/solve-numerically.md#L172`: ">>> f.subs(x, x_value)"
