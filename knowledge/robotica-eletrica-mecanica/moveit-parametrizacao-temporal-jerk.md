---
fontes:
  - https://github.com/moveit/moveit2_tutorials | 28b2499216bc4707ffd | BSD-3-Clause | 2026-12-31
---

# MoveIt 2: TOTG não limita jerk

O TOTG é o default no MoveIt 2 e calcula velocidades e acelerações, mas os algoritmos de parametrização temporal não suportam limites de jerk. Como os novos waypoints podem se desviar da trajetória original dentro de uma tolerância, checagens de colisão adicionais podem ser necessárias. Para limitar jerk, adicione o Ruckig aos `response_adapters` (tipicamente em `ompl_planning.yaml`), abaixo de `AddTimeOptimalParameterization`. Defina os limites de jerk em `joint_limits.yaml`; sem eles, um default é aplicado com um aviso.

Termos: time parameterization parametrização temporal TOTG Ruckig jerk limits response_adapters trajectory trajetória

## Fontes

- moveit/moveit2_tutorials `doc/examples/time_parameterization/time_parameterization_tutorial.rst#L29`: "but none of the time parameterization algorithms support jerk limits."
- moveit/moveit2_tutorials `doc/examples/time_parameterization/time_parameterization_tutorial.rst#L23`: "As a consequence, additional collision checks might be required when using this method."
- moveit/moveit2_tutorials `doc/examples/time_parameterization/time_parameterization_tutorial.rst#L33`: "The Ruckig smoothing algorithm should run after AddTimeOptimalParameterization"
- moveit/moveit2_tutorials `doc/examples/time_parameterization/time_parameterization_tutorial.rst#L31`: "If you do not specify a jerk limit for any joint, a reasonable default will be applied and a warning printed."
