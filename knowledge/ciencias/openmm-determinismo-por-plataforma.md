---
fontes:
  - https://github.com/openmm/openmm | 08dbd565f07016cd523 | MIT e LGPL | 2026-12-31
---

# OpenMM: determinismo depende da plataforma

O determinismo depende da plataforma e das configurações. Segundo a documentação, com PME, as plataformas Reference, OpenCL e CUDA em precisão dupla produzem simulações determinísticas; CUDA em precisão simples e CPU não. Nada disso é garantido em versões futuras. Na CUDA, a propriedade `DeterministicForces` em "true" torna os cálculos de força totalmente determinísticos, com pequena perda de desempenho. Se o determinismo for crítico, verifique se as suas configurações e a plataforma o permitem, em vez de presumi-lo.

Termos: determinism, DeterministicForces, CUDA, CPU platform, PME, reprodutibilidade, precisão

## Fontes

- openmm/openmm `docs-source/usersguide/library/04_platform_specifics.rst#L164`: "using PME on the Reference, OpenCL, and double-precision CUDA will result in"
- openmm/openmm `docs-source/usersguide/library/04_platform_specifics.rst#L165`: "deterministic simulations. Single-precision CUDA and CPU platforms are not"
- openmm/openmm `docs-source/usersguide/library/04_platform_specifics.rst#L96`: "produces fully deterministic results, at the cost of a small decrease in"
- openmm/openmm `docs-source/usersguide/library/04_platform_specifics.rst#L169`: "ensure that your settings and platform allow for this."
