---
fontes:
  - https://github.com/scipy/scipy | c8c136b1b166a24080e | BSD-3-Clause | 2026-12-31
---

# root_scalar: método escolhido e checagem de convergência

Sem `method`, `root_scalar` escolhe pelos argumentos: com `bracket`, usa `brentq`; com `x0` e derivadas, `halley` ou `newton`; com `x0` e `x1` sem derivada, `secant`; só com `x0`, `newton`. No `bracket`, `f` deve ter sinais diferentes nas duas pontas. O retorno é um `RootResults`: antes de usar `root`, verifique `converged` e consulte `flag` para a causa do término. Internamente a chamada é feita com `disp=False`.

Termos: root_scalar brentq newton secant bracket converged raiz convergência

## Fontes

- scipy/scipy `scipy/optimize/_root_scalar.py#L259`: "method = 'brentq'"
- scipy/scipy `scipy/optimize/_root_scalar.py#L267`: "method = 'secant'"
- scipy/scipy `scipy/optimize/_root_scalar.py#L269`: "method = 'newton'"
- scipy/scipy `scipy/optimize/_root_scalar.py#L263`: "method = 'halley'"
- scipy/scipy `scipy/optimize/_root_scalar.py#L99`: "An interval bracketing a root. ``f(x, *args)`` must have different"
- scipy/scipy `scipy/optimize/_root_scalar.py#L130`: "boolean flag indicating if the algorithm exited successfully and"
- scipy/scipy `scipy/optimize/_root_scalar.py#L253`: "kwargs.update(full_output=True, disp=False)"
