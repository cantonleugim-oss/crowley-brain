---
fontes:
  - https://github.com/google-deepmind/mujoco | 7cc70c801112f1403d0 | Apache-2.0 | 2026-12-31
---

# MuJoCo: ângulos e limites no compiler

Em MJCF, `angle` tem default `degree`; `mjModel` sempre usa radianos, pois o compiler converte. Em URDF é sempre `radian`, independentemente do XML. `autolimits` tem default `true`: atributos como `limited`, `forcelimited`, `ctrllimited` e `actlimited` são inferidos da presença do `range` correspondente. Com `false`, um joint limitado precisa de `limited="true"` e `range`, e especificar `range` sem o limite é erro. Também vale saber: `coordinate="global"` não é mais suportado e causa erro.

Termos: MJCF compiler angle degree radian autolimits joint limits URDF graus radianos

## Fontes

- google-deepmind/mujoco `doc/XMLreference.rst#L967`: ":at:`angle`: :at-val:`[radian, degree], "degree" for MJCF, always "radian" for URDF`"
- google-deepmind/mujoco `doc/XMLreference.rst#L969`: "compiler converts degrees into radians, and mjModel always uses radians."
- google-deepmind/mujoco `doc/XMLreference.rst#L912`: ":at:`autolimits`: :at-val:`[false, true], "true"`"
- google-deepmind/mujoco `doc/XMLreference.rst#L917`: "be specified. In this mode, it is an error to specify a range without a limit."
- google-deepmind/mujoco `doc/XMLreference.rst#L963`: "option is no longer supported and will cause an error."
