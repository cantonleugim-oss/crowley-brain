---
fontes:
  - https://github.com/OCA/l10n-brazil | f3c390044b8d202d1df | AGPL-3.0 | 2026-12-31
  - https://github.com/akretion/nfelib | c157e4bd4396ac3a506 | MIT | 2026-12-31
---

# l10n-brazil: documento fiscal é separado da fatura do Odoo

Conceito: o Odoo nativo não tem documento fiscal. A localização cria um modelo próprio, no módulo `l10n_br_fiscal`, que não depende da contabilidade e não se prende a XML ou SOAP; a fatura passa a comandar esse documento por delegação. A operação fiscal é definida por linha do documento, não apenas pela posição fiscal do Odoo. Cuidado: o mesmo texto fala em ausência de padrão nacional de NFS-e, o que diverge da nfelib, que já cobre a NFS-e de padrão nacional. Trate esse trecho como possivelmente desatualizado.

Termos: Odoo, l10n-brazil, documento fiscal, fiscal document, invoice, operação fiscal, localization

## Fontes

- OCA/l10n-brazil `l10n_br_fiscal/readme/DESCRIPTION.md#L27`
- OCA/l10n-brazil `l10n_br_fiscal/readme/DESCRIPTION.md#L56`
- OCA/l10n-brazil `l10n_br_fiscal/readme/DESCRIPTION.md#L105`
- OCA/l10n-brazil `l10n_br_fiscal/readme/DESCRIPTION.md#L186`
- OCA/l10n-brazil `l10n_br_fiscal/readme/DESCRIPTION.md#L75`
- akretion/nfelib `README.md#L28`: "| **NFS-e** (national standard) | yes |"
