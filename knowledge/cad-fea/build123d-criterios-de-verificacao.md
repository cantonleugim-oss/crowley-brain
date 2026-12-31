---
fontes:
  - https://github.com/build123d/build123d | a57e0e9de57b6760ffa | Apache-2.0 | 2026-12-31
---

# Critérios de verificação: is_valid não basta

Confira o resultado com medidas:

- `bounding_box()`: tamanho errado indica dimensão errada.
- `len(part.solids())`: mais de um sólido indica que peças que deveriam se unir não se tocaram.
- `volume`: se não mudou, a operação que deveria adicionar ou cortar não fez nada.

`part.is_valid` é só uma primeira checagem, nem sempre correta. Formas que se intersectam consigo mesmas, mesmo num único vértice, quase certamente são inválidas, ainda que `is_valid` retorne `True`. Em roscas e outras hélices, tende a funcionar melhor dividir em trechos (por exemplo, 180°) reunidos num assembly.

Em superfícies, `shell.is_manifold` indica casca sem aberturas; `Solid(shell)` lança `ValueError` se ela estiver aberta.

Em assemblies, `do_children_intersect()` compara as peças para verificar sobreposição.

Termos: build123d, verification, verificação, is_valid, bounding box, volume, solids, self-intersection, auto-interseção, assembly

## Fontes

- build123d/build123d `docs/how_to/debugging_logging.rst#L28`: "``bounding_box()``, ``volume``, ``len(part.solids())``"
- build123d/build123d `docs/how_to/debugging_logging.rst#L127`: "A bounding box of the wrong size means a dimension went astray. More than"
- build123d/build123d `docs/how_to/debugging_logging.rst#L128`: "one solid means pieces that were meant to join did not touch. A volume"
- build123d/build123d `docs/how_to/debugging_logging.rst#L129`: "that did not change means an operation that was meant to add or cut did"
- build123d/build123d `docs/how_to/debugging_logging.rst#L133`: "first check and not as a verdict: its answer is not always right, so a"
- build123d/build123d `docs/how_to/tips.rst#L91`: "Avoid creating objects that intersect themselves - even if at a single vertex - as these topologies"
- build123d/build123d `docs/how_to/tips.rst#L92`: "will almost certainly be invalid (even if :meth:`~topology.Shape.is_valid` reports a ``True`` value)."
- build123d/build123d `docs/how_to/tips.rst#L95`: "is split into multiple sections - say 180° of a helix - which are then stored in an assembly."
- build123d/build123d `docs/explanation/surface_modeling.rst#L72`: "* ``shell.is_manifold`` is true when the shell has no openings. A solid"
- build123d/build123d `docs/explanation/surface_modeling.rst#L73`: "can only be made from such a shell: ``Solid(shell)`` raises a"
- build123d/build123d `docs/how_to/assemblies.rst#L233`: ":meth:`~topology.Compound.do_children_intersect` compares the parts of an"
- build123d/build123d `docs/tutorials/hinged_box.rst#L501`: "``do_children_intersect`` checks that its parts do not overlap."
