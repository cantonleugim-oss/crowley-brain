---
fontes:
  - https://github.com/akretion/nfelib | c157e4bd4396ac3a506 | MIT | 2026-12-31
---

# nfelib: schema publicado não é schema em produção

Cada pacote de bindings registra `published_at`, `production_live_from` e `additive`. Homologação pode usar o pacote desde a publicação; produção só a partir da implantação pelo autorizador. Ser aditivo não libera o uso antecipado: a produção ainda valida com o XSD anterior e rejeita elementos desconhecidos. Portanto, código que preenche grupos novos não deve ser publicado antes de `production_live_from`. Um aperto de pattern ou um novo elemento obrigatório já torna o pacote não aditivo. Pacote não aditivo com data futura fica fora da versão estável, em branch ou pre-release. Confira a data no cronograma oficial, porque ela muda.

Termos: nfelib, production_live_from, additive, schema package, homologação, produção, release, XSD

## Fontes

- akretion/nfelib `README.md#L348`: "* `production_live_from` — the date the authorizer deploys the package in"
- akretion/nfelib `README.md#L378`: "validates with the previous XSD and rejects unknown elements until its own"
- akretion/nfelib `README.md#L357`: "new mandatory element makes a package non-additive even when no declaration"
- akretion/nfelib `README.md#L382`: "A non-additive package whose production date is still in the future is not"
- akretion/nfelib `README.md#L352`: "when you rely on it: it slips."
