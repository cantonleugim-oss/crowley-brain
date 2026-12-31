---
fontes:
  - https://github.com/scipy/scipy | c8c136b1b166a24080e | BSD-3-Clause | 2026-12-31
---

# solve_ivp: eventos podem ser perdidos

`solve_ivp` detecta eventos procurando mudança de sinal em cada passo: se houver vários cruzamentos de zero dentro de um único passo, eventos podem ser perdidos. `terminal` e `direction` são atributos da própria função de evento, por exemplo `event.terminal = True`. `direction` positivo dispara só de negativo para positivo; negativo, o inverso; 0, ambos. Como verificação, note que `success` é True tanto quando o fim do intervalo é atingido quanto quando ocorre um evento terminal; use `status` (0 ou 1) para distinguir.

Termos: solve_ivp events sign change terminal eventos cruzamento zero

## Fontes

- scipy/scipy `scipy/integrate/_ivp/ivp.py#L260`: "each step, so if multiple zero crossings occur within one step,"
- scipy/scipy `scipy/integrate/_ivp/ivp.py#L261`: "events may be missed. Additionally each `event` function might"
- scipy/scipy `scipy/integrate/_ivp/ivp.py#L271`: "`event` will only trigger when going from negative to positive,"
- scipy/scipy `scipy/integrate/_ivp/ivp.py#L275`: "You can assign attributes like ``event.terminal = True`` to any"
- scipy/scipy `scipy/integrate/_ivp/ivp.py#L394`: "*  1: A termination event occurred."
- scipy/scipy `scipy/integrate/_ivp/ivp.py#L400`: "occurred (``status >= 0``)."
