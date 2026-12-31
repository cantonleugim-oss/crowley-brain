---
fontes:
  - https://github.com/RocketPy-Team/RocketPy | 77bdb6eb8585759afa6 | MIT | 2026-12-31
---

# RocketPy: controladores discretos e contínuos

`sampling_rate` numérico cria um controlador discreto, chamado a cada `1 / sampling_rate` segundos. Com `sampling_rate=None`, o controlador é contínuo e roda em todo passo do integrador; a função então recebe `None`, e contas como `1 / sampling_rate` geram `TypeError` se não houver proteção. Controladores discretos acrescentam os instantes de amostragem como nós de tempo: use `time_overshoot=False` em `Flight` para o integrador parar exatamente neles.

Termos: rocketpy controller sampling_rate time_overshoot discrete continuous airbrakes controlador

## Fontes

- RocketPy-Team/RocketPy `docs/user/controllers.rst#L108`: "the controller function is called at fixed intervals of ``1 / sampling_rate``"
- RocketPy-Team/RocketPy `docs/user/controllers.rst#L114`: "is called at *every* solver step of the numerical integrator. Use this when"
- RocketPy-Team/RocketPy `docs/user/controllers.rst#L122`: "function as ``None``. Any computation such as ``1 / sampling_rate`` (a"
- RocketPy-Team/RocketPy `docs/user/controllers.rst#L124`: "avoid a ``TypeError``."
- RocketPy-Team/RocketPy `docs/user/controllers.rst#L129`: "simulation, so remember to set ``time_overshoot=False`` in the ``Flight``"
