---
fontes:
  - https://github.com/SAP/styleguides | 42dee68d96f2724e6a7 | CC-BY-3.0 | 2026-12-31
---

# Clean ABAP: qual classe base de exceção usar

- `CX_STATIC_CHECK`: erros esperados que o receptor pode tratar (ex.: falha de validação de entrada). Deve constar na assinatura e ser capturada ou repassada.
- `CX_NO_CHECK`: situações em geral irrecuperáveis. Não pode ser declarada em assinaturas de método.
- `CX_DYNAMIC_CHECK`: casos raros, quando o chamador tem controle total e consciente sobre a ocorrência.

O guia observa que a preferência por exceções verificadas contradiz o _Clean Code_ de Robert C. Martin, que recomenda as não verificadas.

Termos: CX_STATIC_CHECK, CX_NO_CHECK, CX_DYNAMIC_CHECK, exceptions, exceções, RAISING, error handling

## Fontes

- SAP/styleguides `clean-abap/CleanABAP.md#L3383`: "throw a checked exception inheriting from `CX_STATIC_CHECK`: failing user input validation,"
- SAP/styleguides `clean-abap/CleanABAP.md#L3396`: "This exception type _must_ be given in method signatures and _must_ be caught or forwarded"
- SAP/styleguides `clean-abap/CleanABAP.md#L3401`: "but contradicts [Robert C. Martin's _Clean Code_],"
- SAP/styleguides `clean-abap/CleanABAP.md#L3420`: "`CX_NO_CHECK` _cannot_ be declared in method signatures,"
- SAP/styleguides `clean-abap/CleanABAP.md#L3440`: "conscious control over whether an exception can occur."
