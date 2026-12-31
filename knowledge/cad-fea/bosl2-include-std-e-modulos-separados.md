---
fontes:
  - https://github.com/BelfrySCAD/BOSL2 | e3d33174a6c971cccd7 | BSD-2-Clause | 2026-12-31
---

# BOSL2: std.scad não traz tudo

`include <BOSL2/std.scad>` traz a biblioteca padrão, mas módulos especializados (gears, screws, threading, hinges etc.) não são incluídos por ele e precisam de `include` separado. A BOSL2 exige OpenSCAD 2021.01 ou posterior e está em estado beta.

Termos: BOSL2 include, std.scad, gears, screws, threading, biblioteca OpenSCAD, versão

## Fontes

- BelfrySCAD/BOSL2 `CLAUDE.md#L51`: "`std.scad` is the main include file. Users write `include <BOSL2/std.scad>` to get the standard library."
- BelfrySCAD/BOSL2 `CLAUDE.md#L55`: "Specialized modules (gears, screws, threading, hinges, etc.) are **not** included by `std.scad` and must be included separately by users."
- BelfrySCAD/BOSL2 `CLAUDE.md#L7`: "It requires OpenSCAD 2021.01 or later. The library is in beta status."
