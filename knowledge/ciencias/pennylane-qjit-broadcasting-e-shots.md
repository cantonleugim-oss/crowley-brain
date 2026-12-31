---
fontes:
  - https://github.com/PennyLaneAI/pennylane | 54007322a6f2a287f65 | Apache-2.0 | 2026-12-31
---

# PennyLane qjit: sem broadcasting nem shot vectors

Sob `qjit`, passar um array como parâmetro de operador para fazer broadcasting do circuito não é suportado. Use `jax.vmap` sobre a função compilada, por exemplo `jax.vmap(qp.qjit(circuit))`; `jax.vmap` não pode ser usado dentro de uma função `qjit`. Shot vectors, como `qp.set_shots((5, 5))`, também não são suportados. Para uma estimativa por lote, amostre com o total de shots e divida as amostras em lotes. Além disso, só transforms com implementação compilada funcionam; os definidos apenas para tapes geram `ValueError` em um QNode dentro de `qjit`.

Termos: qjit, parameter broadcasting, jax.vmap, shot vectors, set_shots, compilação, PennyLane

## Fontes

- PennyLaneAI/pennylane `doc/introduction/sharp_bits.rst#L423`: "supported. Use ``jax.vmap`` on the compiled function instead. ``jax.vmap`` cannot be used *inside* a"
- PennyLaneAI/pennylane `doc/introduction/sharp_bits.rst#L452`: "Shot vectors, such as ``qp.set_shots((5, 5))``, are not supported:"
- PennyLaneAI/pennylane `doc/introduction/sharp_bits.rst#L466`: "To get one estimate per batch of shots, take samples with the total number of shots and split them"
- PennyLaneAI/pennylane `doc/introduction/sharp_bits.rst#L443`: "``ValueError`` when applied to a QNode inside :func:`~.qjit`. For the list, see the "Unsupported"
