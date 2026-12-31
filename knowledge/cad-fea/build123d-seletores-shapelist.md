---
fonte: https://github.com/build123d/build123d
commit: a57e0e9de57b6760ffa71b47b57fbf4bb48a6002
licenca: Apache-2.0
---

# Seletores: Select, ShapeList, GroupBy e operadores

Todo seletor aceita um argumento `Select`, com default `Select.ALL`. `Select.LAST` e `Select.NEW` restringem o resultado ao que a última operação fez.

Uma `ShapeList` tem os mesmos seletores, então dá para refinar em etapas: `part.faces().group_by(Face.area)[0].edges()`.

Atenção: `group_by` não devolve uma `ShapeList`, e sim um `GroupBy`, uma lista de grupos.

Operadores, fáceis de trocar de memória:

- `>` é `sort_by`; `<` é `sort_by` invertido.
- `>>` é o último grupo de `group_by`; `<<` é o primeiro.

Para conferir uma seleção sem viewer, verifique `len(selection)` e o tipo, tamanho e posição de cada item.

## Fontes

- `docs/how_to/topology_selection.rst#L98`: "Every selector takes a :class:`~build_enums.Select` argument, ``Select.ALL`` by"
- `docs/how_to/topology_selection.rst#L99`: "default. ``Select.LAST`` and ``Select.NEW`` narrow the result to what the last"
- `docs/how_to/topology_selection.rst#L119`: "edges of the smallest faces are ``part.faces().group_by(Face.area)[0].edges()``."
- `docs/how_to/topology_selection.rst#L226`: "Rather than returning a |ShapeList|, |group_by| returns a ``GroupBy``, a list of"
- `docs/how_to/topology_selection.rst#L152`: "``part.vertices() > Axis.Z``"
- `docs/how_to/topology_selection.rst#L154`: "|sort_by| reversed"
- `docs/how_to/topology_selection.rst#L156`: "|group_by|, last group"
- `docs/how_to/topology_selection.rst#L158`: "|group_by|, first group"
- `docs/how_to/debugging_logging.rst#L26`: "``len(selection)``, and the type, size and place of each item"
