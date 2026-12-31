---
fonte: https://github.com/build123d/build123d
commit: a57e0e9de57b6760ffa71b47b57fbf4bb48a6002
licenca: Apache-2.0
---

# Builder mode: o objeto entra no modelo ao ser criado

Em builder mode, cada objeto é adicionado ao builder no instante da criação. Por isso, `Cylinder(1, 2).moved(...)` não move nada no modelo: a cópia movida é descartada. Defina a posição antes, com `Locations`.

A mesma armadilha vale para operadores de algebra mode. Subtrair dois `Circle` dentro de `BuildSketch` produz o anel só na variável; o sketch fica com um disco cheio. Use `Mode.SUBTRACT`, ou crie os ingredientes com `mode=Mode.PRIVATE` e entregue o resultado com `insert`.

O default nem sempre é `ADD`: `Hole` usa `SUBTRACT`, e `fillet` e `offset` substituem o que existe.

Para exportar ou medir, use `builder.part` (ou `.sketch`, `.line`, `.sheet`), não o builder.

## Fontes

- `docs/explanation/key_concepts_builder.rst#L70`: "everyone once: **an object is added to its builder at the moment it is"
- `docs/explanation/key_concepts_builder.rst#L92`: "Nothing keeps the moved copy, so it is thrown away, and the part never sees"
- `docs/explanation/key_concepts_builder.rst#L116`: "is made. That is what ``Locations`` is for:"
- `docs/explanation/key_concepts_builder.rst#L136`: "both circles joined together: a solid disc. The subtraction was done on the"
- `docs/explanation/key_concepts_builder.rst#L142`: "therefore works when its ingredients are private and the finished result is"
- `docs/explanation/key_concepts_builder.rst#L143`: "handed over with ``insert``:"
- `docs/explanation/key_concepts_builder.rst#L187`: "a ``Hole`` exists to remove material and so defaults to ``SUBTRACT``, while"
- `docs/explanation/key_concepts_builder.rst#L188`: "operations that reshape what is there, such as ``fillet`` and ``offset``,"
- `docs/explanation/key_concepts_builder.rst#L52`: "The distinction matters because it is the part, not the builder, that is"
