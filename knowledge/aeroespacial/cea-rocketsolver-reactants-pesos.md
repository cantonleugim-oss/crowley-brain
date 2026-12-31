---
fontes:
  - https://github.com/nasa/cea | 7640d8fc756a503db60 | Apache-2.0 | 2026-12-31
---

# CEA RocketSolver: reagentes, pesos, IAC/FAC e congelamento

Se os reagentes diferem dos produtos, passe `reactants=reac` a `cea.RocketSolver`. Sem `reactants`, o solver usa `prod` para os dois, e `solve` exige um peso para cada espécie em `prod.species_names`, inclusive zeros; forma ou tamanho errado gera `ValueError`. Nos exemplos RP-1311, o caso de câmara infinita usa `iac=True`; os casos com `iac=False` informam `mdot` ou `ac_at`. O exemplo 12, de composição congelada a partir da garganta, usa `n_frz = 2`.

Termos: cea RocketSolver reactants weights iac mdot ac_at n_frz frozen foguete

## Fontes

- nasa/cea `docs/source/interfaces/python_api.rst#L38`: "Pass ``reactants=reac`` to ``cea.RocketSolver(prod, reactants=reac)`` when the"
- nasa/cea `docs/source/interfaces/python_api.rst#L41`: "every species in ``prod.species_names`` order, including zeros for absent species."
- nasa/cea `docs/source/interfaces/python_api.rst#L43`: "an invalid shape or length raises ``ValueError`` before the native solver runs."
- nasa/cea `source/bind/python/cea/samples/rp1311/example10.py#L37`: "solver.solve(solution, weights, pc, pi_p, supar=supar, mdot=mdot, iac=False, hc=hc)"
- nasa/cea `source/bind/python/cea/samples/rp1311/example9.py#L37`: "solver.solve(solution, weights, pc, pi_p, supar=supar, ac_at=ac_at, iac=False, hc=hc)"
- nasa/cea `source/bind/python/cea/samples/rp1311/example12.py#L7`: "- frozen composition from the throat"
- nasa/cea `source/bind/python/cea/samples/rp1311/example12.py#L40`: "solver.solve(solution, weights, pc, pi_p, supar=supar, iac=True, hc=hc, n_frz=n_frz)"
