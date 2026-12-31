---
fontes:
  - https://github.com/google-deepmind/mujoco | 7cc70c801112f1403d0 | Apache-2.0 | 2026-12-31
---

# MuJoCo: viewer passivo exige lock() e sync()

`viewer.launch_passive` não bloqueia: seu script é responsável pela temporização e por avançar a física. Como o viewer tem thread própria, segure `lock()` antes de modificar estado de física ou visualização (`mjModel`, `mjData`, `cam`, `opt`, `pert`). Chame `sync()` para o viewer refletir mudanças. Com `state_only=True`, a sincronização é bem mais rápida, mas não capta mudanças arbitrárias, como alterar `mjModel.geom_rgba` por código. No macOS, o script precisa rodar com `mjpython`.

Termos: MuJoCo viewer launch_passive sync lock mjpython macOS visualização thread

## Fontes

- google-deepmind/mujoco `doc/python.rst#L105`: "code to continue execution. In this mode, the user's script is responsible for timing and advancing the physics state,"
- google-deepmind/mujoco `doc/python.rst#L122`: "thread, user code must ensure that it is holding the viewer lock before modifying any physics or visualization"
- google-deepmind/mujoco `doc/python.rst#L135`: "User scripts must call ``sync`` in order for the viewer to reflect physics state changes."
- google-deepmind/mujoco `doc/python.rst#L132`: "either case but changing e.g., ``mjModel.geom_rgba`` via code will be picked up when ``state_only=False`` but not when"
- google-deepmind/mujoco `doc/python.rst#L109`: "On MacOS, ``launch_passive`` requires that the user script is executed via a special ``mjpython`` launcher"
