---
fontes:
  - https://github.com/quantumlib/Cirq | c4962083ae3bf0a360d | Apache-2.0 | 2026-12-31
---

# Cirq: nomes de topo, imutabilidade e nada implícito

Use os nomes expostos no nível do pacote (`cirq.X`, não `cirq.ops.X`), pois caminhos de módulo podem quebrar entre versões. Não modifique `cirq.Gate`, `cirq.Operation`, `cirq.Moment` nem `cirq.ParamResolver` após a criação; crie um novo objeto. `Circuit` pode ser modificado, `FrozenCircuit` não. O Cirq desencoraja fortemente qualquer decomposição ou compilação automática oculta: transformações devem ser iniciadas pelo usuário. Para executar vários circuitos em hardware, prefira `run_sweep` para variantes de circuitos e, quando não for possível, tente `run_batch`.

Termos: Cirq, top-level constructs, immutable, FrozenCircuit, run_sweep, run_batch, boas práticas, imutabilidade

## Fontes

- quantumlib/Cirq `docs/start/best_practices.md#L13`: "For instance, use `cirq.X` and **not** `cirq.ops.X`.  The second version will"
- quantumlib/Cirq `docs/start/best_practices.md#L31`: "`cirq.ParamResolver` should not be modified after creation.  If these objects"
- quantumlib/Cirq `docs/start/best_practices.md#L39`: "Note that `Circuit` objects can be modified, but `FrozenCircuit` objects cannot."
- quantumlib/Cirq `docs/start/best_practices.md#L55`: "respect to hardware execution.  Cirq highly discourages any hidden automatic"
- quantumlib/Cirq `docs/start/best_practices.md#L73`: "*   For hardware execution of multiple circuits, prefer using `run_sweep`  to"
