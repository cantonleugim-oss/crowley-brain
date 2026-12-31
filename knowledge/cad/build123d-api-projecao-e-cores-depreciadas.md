---
fonte: https://github.com/build123d/build123d
commit: a57e0e9de57b6760ffa71b47b57fbf4bb48a6002
licenca: Apache-2.0
---

# Mudanças de API: projeção e cores de exportação

Código escrito de memória pode usar formas antigas:

- `project_to_viewport` agora é `drawing_view`. O nome antigo, com `viewport_origin` e `viewport_up`, funciona por uma release, com aviso de depreciação.
- A forma de `project` para plano foi substituída por `project_to_plane`; a outra função de `project` passou a `project_to_shape`.
- `project_workplane` está depreciado: use o construtor `Plane`.
- Em `ExportSVG`, `ColorIndex`, `ezdxf.colors.RGB` e tuplas RGB 0–255 estão depreciados. Use nomes de cor, hexadecimal ou tuplas RGB(A) normalizadas.
- Em `ExportDXF`, `ColorIndex` ainda funciona, mas emite `DeprecationWarning`.

As formas de cor antigas serão removidas até a versão 1.0.0.

## Fontes

- `docs/how_to/projection/view.rst#L62`: "* ``drawing_view`` was ``project_to_viewport``; the old name, with ``viewport_origin``"
- `docs/how_to/projection/view.rst#L63`: "and ``viewport_up``, works for one release with a deprecation warning."
- `docs/how_to/projection/plane.rst#L152`: "* ``project_to_plane`` replaces the plane form of ``project``, which also"
- `docs/how_to/projection/plane.rst#L155`: "``project_to_plane`` and :ref:`project_to_shape <projection_shape>`."
- `docs/how_to/projection/plane.rst#L156`: "``project_workplane`` is deprecated with it: the ``Plane`` constructor"
- `docs/how_to/import_export.rst#L277`: "The older ``ColorIndex``, ``ezdxf.colors.RGB``, and 0–255 RGB tuple inputs are"
- `docs/how_to/import_export.rst#L278`: "deprecated for SVG export and will be removed at or before version 1.0.0. They"
- `docs/how_to/import_export.rst#L280`: "names, hexadecimal values, or normalized RGB(A) tuples instead."
- `docs/how_to/import_export.rst#L296`: "during the transition but emit a ``DeprecationWarning`` and will be removed at or"
