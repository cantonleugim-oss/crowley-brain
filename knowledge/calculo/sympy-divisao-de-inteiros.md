---
fontes:
  - https://github.com/sympy/sympy | 69d083155e531b0034d | BSD-3-Clause | 2026-12-31
---

# SymPy: número/número é avaliado pelo Python antes

Em expressões SymPy, `<number>/<number>` é avaliado pelo Python antes que o SymPy veja os operandos: `x**(1/2)` vira `x**0.5`, não `sqrt(x)`. Use `x**Rational(1, 2)` ou `x**(S(1)/2)`. O mesmo vale ao copiar uma saída como `22/7` de volta para o código: o resultado é float; use `S("22/7")`. `Rational` só serve para número/número; com símbolos, use `/`.

Termos: sympy Rational sympify integer division float fração exata

## Fontes

- sympy/sympy `doc/src/explanation/gotchas.rst#L333`: "evaluate the two numbers before SymPy has a chance to get"
- sympy/sympy `doc/src/explanation/gotchas.rst#L338`: ">>> x**(1/2)  # evaluates to x**0 or x**0.5"
- sympy/sympy `doc/src/explanation/gotchas.rst#L342`: ">>> x**Rational(1, 2)  # use the Rational class"
- sympy/sympy `doc/src/explanation/gotchas.rst#L367`: ">>> 22/7  #copy and paste gives a float"
- sympy/sympy `doc/src/explanation/gotchas.rst#L378`: ">>> S("22/7")"
- sympy/sympy `doc/src/explanation/gotchas.rst#L382`: ":obj:`~.Rational` only works for number/number and is only meant for"
