---
fontes:
  - https://github.com/AVSLab/basilisk | 6fb01979c5d7749a545 | ISC | 2026-12-31
---

# Basilisk: ordem de execução dos módulos na task

Em `scSim.AddModelToTask("taskName", module, priority)`, o terceiro argumento é uma prioridade inteira opcional: quanto maior o valor, mais cedo o módulo é avaliado. Sem prioridade, o padrão é -1; esses módulos rodam na ordem em que foram adicionados, mas depois dos que têm prioridade. Assim, adicionar um módulo primeiro não garante que ele execute primeiro.

Termos: basilisk AddModelToTask priority execution order módulos prioridade ordem

## Fontes

- AVSLab/basilisk `docs/source/Learn/bskPrinciples/bskPrinciples-2.rst#L38`: "scSim.AddModelToTask("taskName", module, priority)"
- AVSLab/basilisk `docs/source/Learn/bskPrinciples/bskPrinciples-2.rst#L44`: "If ``priority`` argument is not provided, then the priority defaults to -1"
- AVSLab/basilisk `docs/source/Learn/bskPrinciples/bskPrinciples-2.rst#L53`: "The higher the module priority, the earlier it is evaluated."
