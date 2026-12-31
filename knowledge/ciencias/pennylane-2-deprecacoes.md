---
fontes:
  - https://github.com/PennyLaneAI/pennylane | 54007322a6f2a287f65 | Apache-2.0 | 2026-12-31
---

# PennyLane 2: APIs com depreciação pendente

Depreciadas na v2.0.0b1, com remoção em versão futura: `Operation.single_qubit_rot_angles()` (use `qp.single_qubit_zyz_angles(op)`); `simplify` em `PauliSentence`, `FermiSentence` e `BoseSentence` (use `prune`); as propriedades `Operator.hash` e `MeasurementProcess.hash` (use `hash(obj)` do Python); `Operation.basis` (`qp.is_commuting` pode determinar se duas operações comutam); e `qp.templates.layer` (aplique a unitária em um laço for). Depreciações do PennyLane2 emitem `qp.exceptions.PennyLaneDeprecationWarning`.

Termos: deprecation, PennyLaneDeprecationWarning, qp.layer, Operator.hash, Operation.basis, is_commuting, prune, depreciação

## Fontes

- PennyLaneAI/pennylane `doc/development/deprecations.rst#L12`: "* The ``Operation.single_qubit_rot_angles()`` method is deprecated in favour of the new ``qp.single_qubit_zyz_angles(op)`` function, and will be removed in a future release."
- PennyLaneAI/pennylane `doc/development/deprecations.rst#L17`: "* The ``simplify`` method in ``PauliSentence``, ``FermiSentence``, and ``BoseSentence`` are deprecated in favour of ``prune``, and will be removed in a future release."
- PennyLaneAI/pennylane `doc/development/deprecations.rst#L23`: "in a future release. Please use the Python builtin ``hash(obj)`` function instead."
- PennyLaneAI/pennylane `doc/development/deprecations.rst#L28`: "* ``Operation.basis`` is now deprecated. :func:`~pennylane2.is_commuting` can instead be used to determine"
- PennyLaneAI/pennylane `doc/development/deprecations.rst#L35`: "* Using :func:`qp.templates.layer <.templates.layer>` is deprecated and will be removed in a future release. Instead, please apply"
- PennyLaneAI/pennylane `doc/development/deprecations.rst#L6`: "All PennyLane2 deprecations will raise a ``qp.exceptions.PennyLaneDeprecationWarning``. Pending and completed"
