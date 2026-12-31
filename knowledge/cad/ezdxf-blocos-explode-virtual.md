---
fonte: https://github.com/mozman/ezdxf
commit: 74f590eb5fe091d38dbf1a41dff041a3147770e2
licenca: MIT
---

# INSERT: explode() ou virtual_entities()

Para só inspecionar o conteúdo de uma referência de bloco, use `Insert.virtual_entities()`. As entidades virtuais têm as mesmas propriedades das explodidas, mas não têm handle, não entram no banco de entidades nem em um layout.

`Insert.explode()` adiciona as entidades, por padrão, ao mesmo layout da referência. A documentação avisa que o resultado pode não ser perfeito: escala não uniforme distorce TEXT, MTEXT, ATTRIB e HATCH com trechos circulares ou elípticos.

Referências também podem estar aninhadas em blocos anônimos `*U...`. Buscar apenas `INSERT[name=="FLAG"]` no modelspace pode não bastar: consulte também os layouts desses blocos.

## Fontes

- `docs/source/tutorials/blocks.rst#L134`: ":meth:`~ezdxf.entities.Insert.virtual_entities` method."
- `docs/source/tutorials/blocks.rst#L136`: "entities but they are not stored in the entity database, have no handle and are"
- `docs/source/tutorials/blocks.rst#L121`: "path segments.  The "exploded" entities are added to the same layout as the"
- `docs/source/tutorials/blocks.rst#L119`: "A **non-uniform scaling** lead to incorrect results for text entities (TEXT,"
- `docs/source/tutorials/blocks.rst#L95`: "anonymous_block_refs = msp.query(r'INSERT[name ? "^\*U.+"]')"
- `docs/source/tutorials/blocks.rst#L103`: "flag_refs.extend(block.query('INSERT[name=="FLAG"]'))"
