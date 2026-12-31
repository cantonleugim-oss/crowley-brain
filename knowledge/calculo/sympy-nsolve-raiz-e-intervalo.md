---
fontes:
  - https://github.com/sympy/sympy | 69d083155e531b0034d | BSD-3-Clause | 2026-12-31
---

# nsolve: não garante a raiz mais próxima do chute

`solve` e `solveset` não procuram solução numérica; para isso use `nsolve`. `nsolve` não garante achar a raiz mais próxima do ponto inicial: em `x**2 - 1` partindo de `-0.1`, retorna `1`. Para restringir a um intervalo, se houver raiz nele, passe uma tupla com `solver='bisect'`, como `nsolve(x**2 - 1, (-10, 0), solver='bisect')`. Para raízes complexas de funções reais, use ponto inicial não real (por exemplo `I`). Para mais dígitos, use `prec`.

Termos: nsolve numerical solve bisect interval complex root raiz numérica

## Fontes

- sympy/sympy `doc/src/guides/solving/solve-numerically.md#L11`: "{func}`~.solve` and {func}`~.solveset` will not try to find a numeric solution,"
- sympy/sympy `doc/src/guides/solving/solve-numerically.md#L72`: "It is not guaranteed that {func}`~.nsolve` will find the root closest to the"
- sympy/sympy `doc/src/guides/solving/solve-numerically.md#L79`: ">>> nsolve(x**2 - 1, -0.1)"
- sympy/sympy `doc/src/guides/solving/solve-numerically.md#L90`: ">>> nsolve(x**2 - 1, (-10, 0), solver='bisect')"
- sympy/sympy `doc/src/guides/solving/solve-numerically.md#L52`: "To solve for complex roots of real functions, specify a nonreal (either purely"
- sympy/sympy `doc/src/guides/solving/solve-numerically.md#L113`: "You can increase the precision of the solution using `prec`:"
