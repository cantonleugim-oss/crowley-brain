---
fontes:
  - https://github.com/lmfit/uncertainties | defa7500b8d7f17b1fd | BSD-3-Clause | 2026-12-31
---

# uncertainties: limite da propagação linear

`uncertainties` calcula o desvio padrão por aproximação linear; os valores só são aproximações significativas se as incertezas forem "pequenas", isto é, se a função final for bem linear na região provável. Exemplo de falha: `cos(0+/-0.01)` resulta em desvio padrão aproximadamente 0, pois a função é parabólica em torno de 0. Para estimativas mais precisas, a documentação cita `soerp` (segunda ordem) e `mcerp` (Monte Carlo, muito mais lento). `soerp` também dá zero para `x**3` em 0±0.1.

Termos: uncertainties linear error propagation Monte Carlo incerteza propagação

## Fontes

- lmfit/uncertainties `doc/tech_guide.rst#L215`: "This package calculates the standard deviation of mathematical"
- lmfit/uncertainties `doc/tech_guide.rst#L216`: "expressions through the linear approximation of `error propagation"
- lmfit/uncertainties `doc/tech_guide.rst#L238`: "over 0±0.01.  However, ``cos(0+/-0.01)``, yields an approximate"
- lmfit/uncertainties `doc/tech_guide.rst#L243`: "with the soerp_ and mcerp_ packages. The soerp_ package performs"
- lmfit/uncertainties `doc/tech_guide.rst#L246`: "for x = 0±0.1 is calculated as being exactly zero (as with"
- lmfit/uncertainties `doc/tech_guide.rst#L248`: "calculations, and can in principle yield very precise results, but"
