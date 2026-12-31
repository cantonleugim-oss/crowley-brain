---
fontes:
  - https://github.com/OrcaSlicer/OrcaSlicer_WIKI | f34cc6b689149e6e10d | sem licença declarada | 2026-12-31
---

# Pé de elefante: redução gradual e sem efeito com raft

A compensação de pé de elefante vale por inteiro na primeira camada e diminui linearmente nas seguintes, até o número de camadas configurado. Com 0,25 mm em duas camadas, a primeira recebe 0,25 mm, a segunda 0,125 mm e da terceira em diante nada. Só é aplicada quando o objeto é impresso direto na mesa: com raft, é ignorada. Ao conferir dimensões da base de uma peça, considere se havia raft.

Termos: elephant foot compensation, first layer, raft, pé de elefante, primeira camada

## Fontes

- OrcaSlicer/OrcaSlicer_WIKI `print_settings/quality/quality_settings_precision.md#L137`
- OrcaSlicer/OrcaSlicer_WIKI `print_settings/quality/quality_settings_precision.md#L151`
- OrcaSlicer/OrcaSlicer_WIKI `print_settings/quality/quality_settings_precision.md#L161`
