---
fontes:
  - https://github.com/SAP/styleguides | 42dee68d96f2724e6a7 | CC-BY-3.0 | 2026-12-31
---

# Clean ABAP: booleanos com abap_bool

- Declare booleanos com `abap_bool`, não com `char1`.
- Evite o tipo `boolean`: tem um terceiro valor, "undefined", que causa erros sutis.
- Quando precisar de um elemento do dicionário (ex.: campos de DynPro), use `abap_boolean`, porque `abap_bool` é definido no type pool `abap`.
- Compare com `abap_true` e `abap_false`, não com `'X'`, `' '` ou `space`.
- Evite comparar com `INITIAL`.

Termos: abap_bool, abap_true, abap_false, abap_boolean, boolean, Clean ABAP, booleanos

## Fontes

- SAP/styleguides `clean-abap/CleanABAP.md#L1351`: "Don't use the generic type `char1`."
- SAP/styleguides `clean-abap/CleanABAP.md#L1355`: "for example `boolean` supports a third value "undefined" that results in subtle programming errors."
- SAP/styleguides `clean-abap/CleanABAP.md#L1358`: "`abap_bool` cannot be used here because it is defined in the type pool `abap`, not in the data dictionary."
- SAP/styleguides `clean-abap/CleanABAP.md#L1359`: "In this case, resort to `abap_boolean`."
- SAP/styleguides `clean-abap/CleanABAP.md#L1375`: "Don't use the character equivalents `'X'` and `' '` or `space`;"
- SAP/styleguides `clean-abap/CleanABAP.md#L1384`: "Avoid comparisons with `INITIAL`"
