---
fontes:
  - https://github.com/mozman/ezdxf | 74f590eb5fe091d38db | MIT | 2026-12-31
---

# DXF: unidade do modelspace vem de $INSUNITS

Valores de comprimento em DXF não carregam unidade: ela vem do contexto. No modelspace, da variável de cabeçalho `$INSUNITS`; em paperspace e blocos, do atributo `units` do layout. Armadilha: o objeto modelspace também tem `units`, mas o valor é sempre 0 (unitless) e não representa a unidade do desenho. Use `doc.units`, atalho (com validação) para `doc.header['$INSUNITS']`. A doc avisa que essas informações vêm de experimentos com BricsCAD e podem diferir em outros CADs.

Termos: DXF units, $INSUNITS, modelspace, unidades, ezdxf, doc.units, unitless

## Fontes

- mozman/ezdxf `docs/source/concepts/units.rst#L19`: "Any length or coordinate value in DXF is unitless in the first place, there is"
- mozman/ezdxf `docs/source/concepts/units.rst#L22`: "information from the header variable $INSUNITS, paperspace and block layouts get"
- mozman/ezdxf `docs/source/concepts/units.rst#L25`: "represent the modelspace units, this value is always set to 0 "unitless"."
- mozman/ezdxf `docs/source/concepts/units.rst#L38`: "# which is a shortcut (including validation) for"
- mozman/ezdxf `docs/source/concepts/units.rst#L9`: "information in this section is based on experiments with BricsCAD and may differ"
