---
fontes:
  - https://github.com/build123d/build123d | a57e0e9de57b6760ffa | Apache-2.0 | 2026-12-31
---

# build123d: unidades em STL, STEP e 3MF

STL guarda só triângulos: sem cor, nomes nem unidades; quem lê precisa ser informado ou adivinhar. Em `import_stl`, o argumento `model_unit` diz a unidade dos números, e o retorno é uma única `Face` facetada, que serve para exibir e medir e pouco mais. STEP declara a unidade, e `import_step` converte para milímetros ao ler. Modelos build123d são em milímetros salvo decisão contrária. Para o fatiador, 3MF é o formato melhor quando aceito: declara unidades e mantém rótulo e cor.

Termos: STL units, export_step, import_stl, model_unit, 3MF, unidades, malha

## Fontes

- build123d/build123d `docs/how_to/import_export.rst#L108`: "An STL file holds triangles and nothing else: no colour, no names and no"
- build123d/build123d `docs/how_to/import_export.rst#L362`: ":func:`~importers.import_stl` returns a single faceted ``Face``, which"
- build123d/build123d `docs/how_to/import_export.rst#L363`: "can be shown and measured and not much more. Its ``model_unit`` argument"
- build123d/build123d `docs/how_to/import_export.rst#L136`: "millimetres unless you decide otherwise, and ``unit`` says what the"
- build123d/build123d `docs/how_to/import_export.rst#L144`: "``import_step`` converts to millimetres as it reads, so this panel would"
- build123d/build123d `docs/how_to/import_export.rst#L171`: "3MF is the better format where the slicer accepts it, because it holds one"
