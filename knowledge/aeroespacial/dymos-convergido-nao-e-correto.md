---
fontes:
  - https://github.com/OpenMDAO/dymos | daeee14c451694fc29f | Apache-2.0 | 2026-12-31
---

# Dymos: convergência não garante trajetória correta

Uma trajetória convergida na colocação não está necessariamente correta. Verifique com `simulate()` (disponível em `Trajectory` e `Phase`), que integra explicitamente os estados com `scipy.integrate.solve_ivp`, e compare com a solução do timeseries. Uma única execução do modelo apenas calcula objetivo e restrições, inclusive os defeitos de colocação: sem iteração, a saída não é uma trajetória física. `simulate()` também não resolve problemas de valor de contorno.

Termos: dymos simulate collocation defects solve_ivp verification trajetória convergência verificação

## Fontes

- OpenMDAO/dymos `docs/dymos_book/getting_started/intro_to_dymos/intro_ivp.ipynb#L473`: "A converged trajectory isn't necessarily correct"
- OpenMDAO/dymos `docs/dymos_book/getting_started/intro_to_dymos/intro_ivp.ipynb#L476`: "As we mentioned before, the `simulate()` method exists to provide a check on a converged trajectory."
- OpenMDAO/dymos `docs/dymos_book/getting_started/intro_to_dymos/intro_ivp.ipynb#L265`: "It uses the [scipy.integrate.solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) function to propagate the states"
- OpenMDAO/dymos `docs/dymos_book/getting_started/intro_to_dymos/intro_ivp.ipynb#L274`: "**The purpose of a model execution in Dymos is to calculate the objective and constraints for the optimizer.**"
- OpenMDAO/dymos `docs/dymos_book/getting_started/intro_to_dymos/intro_ivp.ipynb#L268`: "However, it cannot solve boundary value problems."
