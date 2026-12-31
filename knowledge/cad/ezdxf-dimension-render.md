---
fonte: https://github.com/mozman/ezdxf
commit: 74f590eb5fe091d38dbf1a41dff041a3147770e2
licenca: MIT
---

# Cotas exigem render()

`add_linear_dim()` não basta: chame `dim.render()` para criar o bloco anônimo com a geometria da cota, que o AutoCAD exige para exibi-la. Ajustes na entidade vão entre a criação e o `render()`.

Use `ezdxf.new(..., setup=True)` para criar os estilos padrão, como `EZDXF`. Um dimstyle inexistente é trocado por `Standard` ao salvar.

O estilo `EZDXF` considera 1 unidade = 1 m e mostra a medida em cm (`dimlfac` = 100).

Na verificação, não exija saída idêntica à do AutoCAD: nem todas as variáveis DIMSTYLE são consideradas. Sem `Matplotlib`, a documentação diz que o texto usa uma fonte monoespaçada abstrata, maior que o necessário.

## Fontes

- `docs/source/tutorials/linear_dimension.rst#L80`: "# Necessary second step to create the BLOCK entity with the dimension geometry."
- `docs/source/tutorials/linear_dimension.rst#L8`: "dimension line defined only by this dimension entity, it also needs an anonymous"
- `docs/source/tutorials/linear_dimension.rst#L81`: "# Additional processing of the DIMENSION entity could happen between adding"
- `docs/source/tutorials/linear_dimension.rst#L62`: "# Use argument setup=True to setup the default dimension styles."
- `docs/source/tutorials/linear_dimension.rst#L98`: "style "Standard" at DXF export by :meth:`save` or :meth:`saveas`"
- `docs/source/tutorials/linear_dimension.rst#L94`: "- the length factor :attr:`dimlfac` = 100, which creates a measurement text in cm."
- `docs/source/tutorials/linear_dimension.rst#L26`: "`Ezdxf` does not consider all DIMSTYLE variables, so the"
- `docs/source/tutorials/linear_dimension.rst#L33`: "package the text properties in `ezdxf` are based on an abstract monospaced font"
