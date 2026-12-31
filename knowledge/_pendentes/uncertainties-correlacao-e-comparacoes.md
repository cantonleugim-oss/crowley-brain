---
fontes:
  - https://github.com/lmfit/uncertainties | defa7500b8d7f17b1fd | BSD-3-Clause | 2026-12-31
pendencia: "citação não confere"
---

# uncertainties: correlação, igualdade e comparações obsoletas

Variáveis criadas por `ufloat` são completamente não correlacionadas entre si, mesmo com valores iguais, mas totalmente correlacionadas consigo mesmas: `x - x` dá `0.0+/-0`, `x - y` mantém incerteza e `x == y` é False. A igualdade não compara valor nominal e incerteza separadamente: exige que a diferença tenha valor nominal 0 e incerteza 0. O suporte a comparar variáveis com incerteza está obsoleto e será removido na versão 4.0. Comparações de magnitude usam os valores nominais. Combinadas com a igualdade, podem surpreender: com mesmo valor nominal e incertezas diferentes, `a >= b` é False. Se a intenção for comparar só os valores nominais, compare `a.nominal_value` e `b.nominal_value` explicitamente.

Termos: uncertainties ufloat correlation equality comparison deprecated correlação igualdade comparação

## Fontes

- lmfit/uncertainties `doc/user_guide.rst#L123`: "(and  :func:`ufloat_fromstr`) are completely uncorrelated with each other, but"
- lmfit/uncertainties `doc/user_guide.rst#LNone`: "False"
- lmfit/uncertainties `doc/user_guide.rst#L213`: "difference of the two calculations has a nominal value of 0 *and* an"
- lmfit/uncertainties `doc/user_guide.rst#L177`: "Support for comparing variables with uncertainties is deprecated and will be"
- lmfit/uncertainties `doc/user_guide.rst#L178`: "removed in Uncertainties 4.0."
- lmfit/uncertainties `doc/user_guide.rst#L229`: "approach of comparing nominal values.  That is"
- lmfit/uncertainties `doc/user_guide.rst#L255`: ">>> a.nominal_value >= b.nominal_value"
