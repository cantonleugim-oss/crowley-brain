---
fontes:
  - https://github.com/BelfrySCAD/BOSL2 | e3d33174a6c971cccd7 | BSD-2-Clause | 2026-12-31
---

# BOSL2: tags, diff() e módulos não attachable

`diff()` subtrai as formas marcadas com as tags de remoção (padrão `"remove"`; manter: `"keep"`). Cada objeto tem no máximo uma tag, e `tag()` é herdada pelos filhos; use `tag("")` para remover ou `tag_this()` para não propagar. Operações por tag só funcionam corretamente com filhos attachable. `text()`, `linear_extrude()`, `rotate_extrude()`, `polygon()`, `polyhedron()`, `import()`, `hull()`, `difference()` e outros não são: envolva-os em `force_tag()`.

Termos: BOSL2 tags, diff, force_tag, attachable, diferença, OpenSCAD

## Fontes

- BelfrySCAD/BOSL2 `tutorials/Attachment-Tags.md#L7`: "Each object can have no more than one tag at a time.  The reason that"
- BelfrySCAD/BOSL2 `tutorials/Attachment-Tags.md#L88`: "remove tag is "remove" and the default keep tag is "keep".  In this example we rely on the"
- BelfrySCAD/BOSL2 `tutorials/Attachment-Tags.md#L47`: "Remember that tags applied with `tag()` are inherited by children.  In this case, we need to explicitly"
- BelfrySCAD/BOSL2 `tutorials/Attachment-Tags.md#L111`: "Tags (and therefore tag-based operations like `diff()`) only work correctly with attachable"
- BelfrySCAD/BOSL2 `tutorials/Attachment-Tags.md#L114`: "`polygon()`, `polyhedron()`, `import()`, `surface()`, `union()`, `difference()`,"
- BelfrySCAD/BOSL2 `tutorials/Attachment-Tags.md#L118`: "`force_tag()` module to specify their tags.  For example:"
