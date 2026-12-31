---
fontes:
  - https://github.com/build123d/build123d | a57e0e9de57b6760ffa | Apache-2.0 | 2026-12-31
---

# Sweep guiado com kernel OpenCascade 8.0

Com o kernel OpenCascade 8.0, o sweep guiado só é confiável em caminho `Bezier`. Em `Line` ou `Spline` com mais de cerca de dez unidades, o resultado pode sair distorcido sem aviso, inválido ou falhar. A causa é um defeito do kernel (OCCT issue 1681). Verifique o resultado contra algo conhecido, como o volume ou um corte transversal, e, se `binormal` ou `support` derem a forma desejada, use-os. O sweep guiado também é de longe o mais lento.

Termos: guided sweep, OpenCascade 8.0, Bezier, Spline, varredura guiada, binormal

## Fontes

- build123d/build123d `docs/how_to/sweeping.rst#L334`: "With the OpenCascade 8.0 kernel a guided sweep can only be relied on"
- build123d/build123d `docs/how_to/sweeping.rst#L336`: "a ``Spline`` longer than about ten units the result can be distorted"
- build123d/build123d `docs/how_to/sweeping.rst#L341`: "Check a guided sweep against something known about it, its volume or"
- build123d/build123d `docs/how_to/sweeping.rst#L342`: "a slice across it, and where ``binormal`` or ``support`` gives the"
- build123d/build123d `docs/how_to/sweeping.rst#L329`: "A guided sweep is also much the slowest of these: this track takes tens"
