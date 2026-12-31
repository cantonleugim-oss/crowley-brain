---
fontes:
  - https://github.com/rdkit/rdkit | a1fef4de7b288ac50d3 | BSD-3-Clause | 2026-12-31
---

# RDKit: SMILES canônico não é estável entre versões

Não presuma que SMILES canônicos gerados por versões diferentes do RDKit sejam idênticos. Em 2022.09, mudanças no uso da quiralidade atômica alteraram o ranking canônico e o SMILES canônico. Em 2023.03, mudaram SMILES e CXSMILES de moléculas com estereoquímica avançada (stereo groups), afetando também MolHash e RegistrationHash nesses casos. Em 2023.09, a informação de stereo groups deixou de ser usada na canonicalização quando não se gera CXSMILES. O documento de mudanças incompatíveis geralmente não inclui alterações de resultado causadas por correções de bugs; consulte também as notas de versão.

Termos: canonical SMILES, canonicalization, stereo groups, CXSMILES, RegistrationHash, SMILES canônico, versão, estereoquímica

## Fontes

- rdkit/rdkit `Docs/Book/BackwardsIncompatibleChanges.md#L61`: "mean that canonical atom ranking and canonical SMILES generated with this RDKit"
- rdkit/rdkit `Docs/Book/BackwardsIncompatibleChanges.md#L51`: "This change also affects the output of the MolHash and RegistrationHash code when applied to molecules with enhanced stereo."
- rdkit/rdkit `Docs/Book/BackwardsIncompatibleChanges.md#L39`: "process if CXSMILES are not being generated."
- rdkit/rdkit `Docs/Book/BackwardsIncompatibleChanges.md#L7`: "generally include changes in results that arise due to bug fixes; we try to call"
