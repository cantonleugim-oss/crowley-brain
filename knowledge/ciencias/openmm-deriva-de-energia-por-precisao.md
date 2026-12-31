---
fontes:
  - https://github.com/openmm/openmm | 08dbd565f07016cd523 | MIT e LGPL | 2026-12-31
---

# OpenMM: deriva de energia conforme a precisão

Referência para validação: em um teste com ubiquitina em solvente implícito OBC (CUDA, integrador Verlet, passo de 0,5 fs, sem restrições nem cutoff), a deriva de longo prazo da energia foi de 3,98 kJ/mol/ns em precisão simples, 0,217 em mista e 0,00100 em dupla. Em precisão mista e dupla, a deriva é quase toda difusiva, com deriva sistemática desprezível. Esses números não são limites universais: parâmetros de simulação diferentes dão resultados diferentes.

Termos: energy drift, energy conservation, mixed precision, single precision, conservação de energia, validação, Verlet

## Fontes

- openmm/openmm `docs-source/usersguide/library/07_testing_validation.rst#L108`: "platform, a Verlet integrator, a time step of 0.5 fs, no constraints, and no"
- openmm/openmm `docs-source/usersguide/library/07_testing_validation.rst#L124`: "kJ/mole/ns for single precision, 0.217 kJ/mole/ns for mixed precision, and"
- openmm/openmm `docs-source/usersguide/library/07_testing_validation.rst#L125`: "0.00100 kJ/mole/ns for double precision.  In the more commonly reported units of"
- openmm/openmm `docs-source/usersguide/library/07_testing_validation.rst#L129`: "Be aware that different simulation parameters will give different results."
