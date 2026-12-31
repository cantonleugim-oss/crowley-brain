---
fontes:
  - https://github.com/hgrecco/pint | bbbb2451b8ffc5d65f6 | BSD-3-Clause | 2026-12-31
---

# Pint: wraps estrito por padrão e um único registro

`ureg.wraps` é estrito por padrão: argumentos com unidade declarada precisam ser Quantity (ou string), senão há `ValueError`. Com `strict=False`, um número puro é aceito e presume-se que já está na unidade correta, ou seja, não há checagem. Quanto a registros: não existem unidades globais, e não se deve operar entre quantidades de registros diferentes; somar `10 * UnitRegistry().meter` de duas instâncias levanta `ValueError`. Instancie o registro em um só lugar; se houver pickle, use também `set_application_registry`.

Termos: pint wraps strict UnitRegistry shared registry registro unidades

## Fontes

- hgrecco/pint `docs/advanced/wrapping.rst#L92`: "By default, the function is wrapped in `strict` mode. In this mode,"
- hgrecco/pint `docs/advanced/wrapping.rst#L102`: "ValueError: A wrapped function using strict=True requires quantity or a string for all arguments with not None units. (error found for meter, 1.0)"
- hgrecco/pint `docs/advanced/wrapping.rst#L114`: "In this mode, the value is assumed to have the correct units."
- hgrecco/pint `docs/getting/pint-in-your-projects.rst#L40`: ".. warning:: There are no global units in Pint. All units belong to a registry and"
- hgrecco/pint `docs/getting/pint-in-your-projects.rst#L52`: "ValueError: Cannot operate with Quantity and Quantity of different registries."
- hgrecco/pint `docs/getting/pint-in-your-projects.rst#L11`: "The best way to do this is by instantiating the registry in a single place. For"
- hgrecco/pint `docs/getting/pint-in-your-projects.rst#L37`: "set_application_registry(ureg)"
