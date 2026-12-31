---
fontes:
  - https://github.com/scipy/scipy | c8c136b1b166a24080e | BSD-3-Clause | 2026-12-31
---

# solve_ivp: tolerâncias padrão são frouxas e controlam erro local

Em `solve_ivp`, os padrões são `rtol=1e-3` e `atol=1e-6`. O solver mantém a estimativa do erro local abaixo de `atol + rtol * abs(y)`. Se `atol` for maior que `rtol * abs(y)`, o número de dígitos corretos não é garantido. Para que `rtol` domine, escolha `atol` menor que o menor valor esperado de `rtol * abs(y)`. Se as componentes de `y` têm escalas diferentes, pode ajudar passar `atol` como array de shape (n,). Além disso, `rtol` abaixo de `100 * EPS` gera aviso e é elevado a esse piso.

Termos: solve_ivp rtol atol tolerance local error tolerância EDO

## Fontes

- scipy/scipy `scipy/integrate/_ivp/ivp.py#L311`: "estimates less than ``atol + rtol * abs(y)``. Here `rtol` controls a"
- scipy/scipy `scipy/integrate/_ivp/ivp.py#L316`: "allowable error. If `atol` is larger than ``rtol * abs(y)`` the"
- scipy/scipy `scipy/integrate/_ivp/ivp.py#L317`: "number of correct digits is not guaranteed. Conversely, to achieve the"
- scipy/scipy `scipy/integrate/_ivp/ivp.py#L322`: "1e-3 for `rtol` and 1e-6 for `atol`."
- scipy/scipy `scipy/integrate/_ivp/common.py#L48`: "if np.any(rtol < 100 * EPS):"
- scipy/scipy `scipy/integrate/_ivp/common.py#L52`: "rtol = np.maximum(rtol, 100 * EPS)"
