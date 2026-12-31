---
fontes:
  - https://github.com/Cantera/cantera | 7473f0364d7f76d719d | BSD-3-Clause | 2026-12-31
---

# Cantera 4.0: arrays em C++ passam a usar std::span

No Cantera 4.0 (marcado como em desenvolvimento nas notas de versão), métodos C++ que operam em arrays recebem `std::span` em vez de ponteiros ou referências a `std::vector`. Exemplo: `Phase::getMoleFractions(double* x)` virou `Phase::getMoleFractions(span<double> x)`. Argumentos extras de tamanho foram removidos, como em `PlasmaPhase::setElectronEnergyLevels`. Vários métodos que retornavam referências a `std::vector`, como `Phase::molecularWeights()`, agora retornam `std::span`. Código escrito para 3.2 ou anterior pode precisar de atualização.

Termos: Cantera 4.0, std::span, getMoleFractions, molecularWeights, breaking change, C++, migração de API

## Fontes

- Cantera/cantera `doc/sphinx/reference/releasenotes/v4.0.md#L3`: "*Under development*"
- Cantera/cantera `doc/sphinx/reference/releasenotes/v4.0.md#L17`: "replaced with `Phase::getMoleFractions(span<double> x)`."
- Cantera/cantera `doc/sphinx/reference/releasenotes/v4.0.md#L46`: "For methods that had an extra argument specifying array sizes, this argument has"
- Cantera/cantera `doc/sphinx/reference/releasenotes/v4.0.md#L52`: "have been updated to return `std::span` instead. For example,"
