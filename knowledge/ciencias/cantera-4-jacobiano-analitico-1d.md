---
fontes:
  - https://github.com/Cantera/cantera | 7473f0364d7f76d719d | BSD-3-Clause | 2026-12-31
---

# Cantera 4.0: Jacobiano analítico padrão em chamas 1D

Nas notas do Cantera 4.0 (em desenvolvimento), o Jacobiano analítico passa a ser o padrão em simulações de chama 1D. A propriedade `jacobian_mode` aceita `"auto"` (padrão), `"analytic"` e `"finite-difference"`. Armadilha: em `"auto"`, quando o modo analítico não é suportado, há retorno silencioso a diferenças finitas. `"analytic"` gera erro se a avaliação analítica não estiver disponível, por falta de derivadas de composição na cinética ou por transporte multicomponente ativo. As estatísticas por malha agora vêm de `Sim1D.solver_stats`; propriedades como `grid_size_stats` e `jacobian_time_stats` estão obsoletas.

Termos: analytic Jacobian, jacobian_mode, 1D flame, Sim1D, solver_stats, chama 1D, Jacobiano analítico

## Fontes

- Cantera/cantera `doc/sphinx/reference/releasenotes/v4.0.md#L81`: "- Make an analytic Jacobian the default for 1D flame simulations. The species"
- Cantera/cantera `doc/sphinx/reference/releasenotes/v4.0.md#L90`: "(the default; analytic where supported, silent fallback to finite differences"
- Cantera/cantera `doc/sphinx/reference/releasenotes/v4.0.md#L92`: "(which raises if analytic evaluation was requested but is unavailable because"
- Cantera/cantera `doc/sphinx/reference/releasenotes/v4.0.md#L105`: "are deprecated in favor of `solver_stats`."
