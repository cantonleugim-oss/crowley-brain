---
fontes:
  - https://github.com/stack-of-tasks/pinocchio | 80621ed3260e4c3d86b | BSD-2-Clause | 2026-12-31
---

# Pinocchio: nq pode ser diferente de nv

Em juntas não euclidianas, a dimensão da configuração (`nq`) pode diferir da velocidade (`nv`). Um humanoide com free joint na base tem `nq = nv + 1`: a junta tem 6 graus de liberdade, mas 7 coordenadas, incluindo um quaternion que precisa estar normalizado. Uma junta esférica usa 4 valores de configuração para 3 de velocidade. Para avançar a configuração, o exercício de cinemática inversa usa `pin.integrate(robot.model, q, vq * dt)`. Verificação: confira `model.nq`, `model.nv` e a norma do quaternion.

Termos: Pinocchio nq nv quaternion free-flyer configuration integrate configuração quatérnio junta flutuante

## Fontes

- stack-of-tasks/pinocchio `doc/d-practical-exercises/2-invgeom.md#L269`: "freedom. For the humanoid, `nq = nv + 1`."
- stack-of-tasks/pinocchio `doc/d-practical-exercises/2-invgeom.md#L272`: "quaternion. The additional constraint is that these 4 coefficients must"
- stack-of-tasks/pinocchio `doc/e-development/Implement_a_new_joint.md#L108`: "| **Spherical** | `joint-spherical.hpp` | 4 | 3 | 3-DOF rotation using quaternion |"
- stack-of-tasks/pinocchio `doc/d-practical-exercises/3-invkine.md#L117`: "q = pin.integrate(robot.model, q, vq * dt)"
