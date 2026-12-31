---
fontes:
  - https://github.com/python-control/python-control | bfe9380eedcfbc6e57c | BSD-3-Clause | 2026-12-31
---

# python-control: formato de séries temporais e timebase

Nas séries temporais do python-control, colunas são instantes e linhas são componentes (`U[1, :]` é a segunda entrada no tempo). Em `scipy.signal` é o contrário: transponha os arrays 2D ao trocar dados. No `dt` dos sistemas: `0` é tempo contínuo (padrão); `>0`, discreto com esse período; `True`, discreto sem período especificado; `None`, sem timebase. Sistemas combinados precisam ter timebases compatíveis.

Termos: python-control time series scipy.signal transpose dt timebase discrete tempo discreto

## Fontes

- python-control/python-control `doc/response.rst#L113`: "values that change over time.  A common set of conventions is used for"
- python-control/python-control `doc/response.rst#L114`: "returning such data: columns represent different points in time, rows are"
- python-control/python-control `doc/response.rst#L126`: "interchanged.  Thus, all 2D values must be transposed when they"
- python-control/python-control `doc/linear.rst#L310`: "* `dt` = 0: continuous-time system (default)"
- python-control/python-control `doc/linear.rst#L311`: "* `dt` > 0: discrete-time system with sampling period `dt`"
- python-control/python-control `doc/linear.rst#L312`: "* `dt` = True: discrete time with unspecified sampling period"
- python-control/python-control `doc/linear.rst#L313`: "* `dt` = None: no timebase specified (see below)"
- python-control/python-control `doc/linear.rst#L315`: "Systems must have compatible timebases in order to be combined. A"
