---
fontes:
  - https://github.com/mozman/ezdxf | 74f590eb5fe091d38db | MIT | 2026-12-31
---

# INSERT não converte unidades de bloco

Cada definição de bloco pode ter unidade própria, mas não há conversão implícita, nem nos CADs nem no `ezdxf`. Ao inserir um bloco em um layout com outra unidade, aplique a escala explicitamente nos atributos do `Insert` (`xscale`, ...). Exemplo: modelspace em metros e bloco em centímetros pede escala 0.01 em x, y e z. `units.conversion_factor(doc.units, my_block.units)` retorna 100 nesse caso, então a escala do bloco é `1.0/factor`, e não `factor`.

Termos: block units, INSERT, scale factor, conversion_factor, escala de bloco, xscale

## Fontes

- mozman/ezdxf `docs/source/concepts/units.rst#L45`: "implicit unit conversion applied, not in CAD applications and not in `ezdxf`."
- mozman/ezdxf `docs/source/concepts/units.rst#L51`: "centimeters, x-, y- and z-scaling has to be 0.01:"
- mozman/ezdxf `docs/source/concepts/units.rst#L69`: "# factor = 100 for 1m is 100cm"
- mozman/ezdxf `docs/source/concepts/units.rst#L71`: "block_ref.set_scale(1.0/factor)"
