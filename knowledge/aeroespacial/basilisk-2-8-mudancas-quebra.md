---
fontes:
  - https://github.com/AVSLab/basilisk | 6fb01979c5d7749a545 | ISC | 2026-12-31
---

# Basilisk 2.8: BSK_ERROR interrompe e recorders mudaram

Desde a 2.8.0, simulações que registravam `BSK_ERROR` e esperavam continuar passam a levantar `BasiliskError` e param imediatamente. Consultar tipos não numéricos em recorders agora devolve um array numpy dos próprios objetos, não mais um array de dicionários achatados; código antigo pode falhar em tempo de execução. O recomendado é adaptar. A flag `--recorderPropertyRollback True` recuperava o formato legado, mas tinha remoção completa prevista para 2026/07: confirme na versão em uso antes de contar com ela.

Termos: basilisk BSK_ERROR BasiliskError recorder breaking change 2.8 gravador

## Fontes

- AVSLab/basilisk `docs/source/Support/bskKnownIssues/2.8.rst#L16`: "will now raise a ``BasiliskError`` exception and stop the simulation immediately."
- AVSLab/basilisk `docs/source/Support/bskKnownIssues/2.8.rst#L18`: "be a numpy array of dictionaries with flattened data. Now, it's a numpy array of the objects as if they"
- AVSLab/basilisk `docs/source/Support/bskKnownIssues/2.8.rst#L21`: "at the time, Basilisk can be compiled with ``python conanfile.py --recorderPropertyRollback True`` to"
- AVSLab/basilisk `docs/source/Support/bskKnownIssues/2.8.rst#L23`: "output format are slated for complete removal in 2026/07."
