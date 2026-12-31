---
fontes:
  - https://github.com/hgrecco/pint | bbbb2451b8ffc5d65f6 | BSD-3-Clause | 2026-12-31
---

# Pint: temperaturas com offset e unidades delta

`degC` e `degF` são unidades não multiplicativas. `25.4 * ureg.degC` levanta `OffsetUnitCalculusError`; crie com `Q_(25.4, ureg.degC)`. Subtrair duas temperaturas com offset produz `delta_degree_Celsius`; somar duas levanta erro, por ambiguidade. Para diferenças, use `delta_degC`. Com `autoconvert_offset_to_baseunit=True`, o comportamento muda: em várias multiplicações e divisões o valor é convertido automaticamente para a unidade base. No parser, `degC/meter` é lido como `delta_degree_Celsius / meter`.

Termos: pint degC delta_degC offset temperature OffsetUnitCalculusError temperatura

## Fontes

- hgrecco/pint `docs/user/nonmult.rst#L7`: "Unlike meters and seconds, the temperature units fahrenheits and"
- hgrecco/pint `docs/user/nonmult.rst#L8`: "celsius are non-multiplicative units. These temperature units are"
- hgrecco/pint `docs/user/nonmult.rst#L122`: "OffsetUnitCalculusError: Ambiguous operation with offset unit (degC)."
- hgrecco/pint `docs/user/nonmult.rst#L51`: "Subtraction of two temperatures given in offset units yields a *delta* unit:"
- hgrecco/pint `docs/user/nonmult.rst#L96`: "Because of this ambiguity pint raises an error for the addition of two"
- hgrecco/pint `docs/user/nonmult.rst#L142`: "will convert the quantities with offset units automatically to the"
- hgrecco/pint `docs/user/nonmult.rst#L168`: "delta_degree_Celsius / meter"
