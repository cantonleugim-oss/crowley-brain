---
fontes:
  - https://github.com/rdkit/rdkit | a1fef4de7b288ac50d3 | BSD-3-Clause | 2026-12-31
---

# RDKit: conformações com ETKDGv3 e AddHs

Desde a versão 2024.03, `ETKDGv3` é o método padrão de geração de conformações (ETKDG é o padrão desde 2018.09). Por padrão, as moléculas do RDKit não têm átomos de H explícitos no grafo; como eles importam para geometrias realistas, em geral chame `Chem.AddHs()` antes de gerar o 3D e, se necessário, remova depois com `Chem.RemoveHs()`. Para reprodutibilidade, defina `params.randomSeed` em um objeto `AllChem.ETKDGv3()`. Atenção ao usar MMFF: a tipagem de átomos usa um modelo de aromaticidade próprio, então as flags de aromaticidade da molécula são modificadas após chamar métodos relacionados ao MMFF.

Termos: RDKit, ETKDGv3, EmbedMolecule, AddHs, conformer generation, conformação 3D, hidrogênios, randomSeed

## Fontes

- rdkit/rdkit `Docs/Book/GettingStartedInPython.rst#L698`: "generation method. Since the 2024.03 release ETKDGv3 is the default."
- rdkit/rdkit `Docs/Book/GettingStartedInPython.rst#L724`: "RDKit molecules do not have H atoms explicitly present in the graph,"
- rdkit/rdkit `Docs/Book/GettingStartedInPython.rst#L327`: ">>> params.randomSeed = 0xf00d # optional random seed for reproducibility"
- rdkit/rdkit `Docs/Book/GettingStartedInPython.rst#L710`: "atom typing code uses its own aromaticity model, so the aromaticity flags of the"
