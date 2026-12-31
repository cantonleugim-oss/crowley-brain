---
fontes:
  - https://github.com/nfephp-org/sped-nfe | 390b142e70b78abf709 | MIT, LGPL-3.0 ou GPL-3.0 | 2026-12-31
---

# sped-nfe (PHP): schema, requisitos e limite com eCPF

O README indica o schema XSD PL_010i (07/12/2026). O mínimo é PHP 7.4, com extensões como `ext-soap` e `ext-openssl`, além de `sped-common`. Instale com `composer require nfephp-org/sped-nfe`. Para emissor pessoa física com eCPF, o README afirma que CE, PR e SP não aceitam a emissão; AM e GO não puderam ser verificados. DANFE e outros impressos ficam em pacote separado, `sped-da`.

Termos: sped-nfe, NFePHP, PHP, PL_010i, eCPF, composer, pessoa física, schema XSD

## Fontes

- nfephp-org/sped-nfe `README.md#L7`: "- Schema XSD PL_010i (07/12/2026)"
- nfephp-org/sped-nfe `README.md#L81`: "- PHP 7.x (minimo PHP 7.4 veja sempre nos badges)"
- nfephp-org/sped-nfe `README.md#L31`: "> Os estados de **CE**, **PR** e **SP** **NÃO ACEITAM EMISSÃO com eCPF**"
- nfephp-org/sped-nfe `README.md#L33`: "> AM e GO não foi possivel verificar por problemas na comunicação"
- nfephp-org/sped-nfe `README.md#L96`: "> - [sped-da](https://github.com/nfephp-org/sped-da) Geração dos documentos impressos (DANFE, DACTE, etc.)"
