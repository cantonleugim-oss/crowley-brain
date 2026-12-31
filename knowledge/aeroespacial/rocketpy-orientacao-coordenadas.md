---
fontes:
  - https://github.com/RocketPy-Team/RocketPy | 77bdb6eb8585759afa6 | MIT | 2026-12-31
---

# RocketPy: orientação do sistema de coordenadas do foguete

Em `Rocket`, `coordinate_system_orientation` aceita `nose_to_tail` ou `tail_to_nose`; o padrão é `tail_to_nose`. A origem é arbitrária, pode até ficar fora do foguete, mas todas as posições daquela classe precisam ser relativas à mesma origem. O sinal de `center_of_mass_without_motor` depende da escolha: no exemplo da documentação, é negativo com `tail_to_nose` e positivo com `nose_to_tail`. Esse sinal vale para a origem do exemplo, não é regra geral. Os exemplos de motor usam outra convenção de nomes, como `nozzle_to_combustion_chamber`.

Termos: rocketpy coordinate_system_orientation tail_to_nose nose_to_tail center of mass posições

## Fontes

- RocketPy-Team/RocketPy `docs/user/positions.rst#L30`: "Can either be ``nose_to_tail`` or ``tail_to_nose``."
- RocketPy-Team/RocketPy `docs/user/positions.rst#L17`: "all positions of that class must be relative to the same origin."
- RocketPy-Team/RocketPy `docs/user/positions.rst#L66`: "When ``coordinate_system_orientation = tail_to_nose`` (the default), we have"
- RocketPy-Team/RocketPy `docs/user/positions.rst#L67`: "that, in this example, ``center_of_mass_without_motor`` is negative."
- RocketPy-Team/RocketPy `docs/user/positions.rst#L64`: "- The coordinate system origin does not need to be inside the rocket. It can"
- RocketPy-Team/RocketPy `docs/user/positions.rst#L69`: "``center_of_mass_without_motor`` is positive."
- RocketPy-Team/RocketPy `docs/user/motors/solidmotor.rst#L55`: "coordinate_system_orientation="nozzle_to_combustion_chamber","
