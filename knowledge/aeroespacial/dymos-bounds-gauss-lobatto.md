---
fontes:
  - https://github.com/OpenMDAO/dymos | daeee14c451694fc29f | Apache-2.0 | 2026-12-31
---

# Dymos: bounds de estado em Gauss-Lobatto não são restrições de trajetória

Em fases Gauss-Lobatto, `lower`/`upper` de um estado não equivalem a uma restrição de caminho. Os estados são fornecidos só nos nós de transcrição de estado e interpolados até os nós de colocação; os bounds não agem sobre os valores interpolados, que podem violar o limite. `add_path_constraint` impõe a restrição no NLP e é a única opção para saídas da ODE. O custo é um número consideravelmente maior de restrições, embora o impacto costume ser pequeno.

Termos: dymos gauss-lobatto state bounds path constraint add_path_constraint limites restrição

## Fontes

- OpenMDAO/dymos `docs/dymos_book/features/phases/constraints.ipynb#L136`: "Bounds on states in Gauss-Lobatto Phases are **not** equivalent to path constraints."
- OpenMDAO/dymos `docs/dymos_book/features/phases/constraints.ipynb#L138`: "Therefore, the bounds will have no impact on these interpolated values which therefore may not satisfy the bounds, as one might expect."
- OpenMDAO/dymos `docs/dymos_book/features/phases/constraints.ipynb#L141`: "Phases also support the `add_path_constraint` method, which imposes path constraints as constraints in the NLP problem."
