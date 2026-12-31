---
fontes:
  - https://github.com/nasa/cea | 7640d8fc756a503db60 | Apache-2.0 | 2026-12-31
---

# CEA em Python: unidades e entalpia de câmara

A API Python do CEA não converte unidades por padrão: entradas e saídas usam as unidades documentadas do CEA, e a conversão fica com o usuário, via `cea.units`. Nos exemplos, a pressão de câmara `pc` é dada em bar. A entalpia `hc` passada a `solve` é normalizada por `cea.R`: calcula-se `calc_property(cea.ENTHALPY, ...)` e divide-se por `cea.R`. As frações em massa dos reagentes podem ser obtidas da razão O/F com `of_ratio_to_weights`, na ordem `oxidant_weights`, `fuel_weights`, `of_ratio`.

Termos: cea python units bar enthalpy hc of_ratio unidades entalpia mistura

## Fontes

- nasa/cea `docs/source/interfaces/python_api.rst#L5`: "No unit conversions are performed by default; inputs and outputs are in the documented CEA units, and users are responsible for converting as needed."
- nasa/cea `docs/source/interfaces/python_api.rst#L6`: "Use the conversion factors in :mod:`cea.units` when working across unit systems."
- nasa/cea `docs/source/examples/rocket/example8.rst#L37`: "pc = 53.3172  # Chamber pressure (bar)"
- nasa/cea `docs/source/examples/rocket/example8.rst#L68`: "hc = reac.calc_property(cea.ENTHALPY, weights, T_reactant)/cea.R"
- nasa/cea `docs/source/examples/rocket/example8.rst#L61`: "weights = reac.of_ratio_to_weights(oxidant_weights, fuel_weights, of_ratio)"
