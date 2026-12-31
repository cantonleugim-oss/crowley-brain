---
fontes:
  - https://github.com/CoolProp/CoolProp | baea174106fc9c046da | MIT | 2026-12-31
---

# CoolProp: estado de referência de entalpia e entropia

Entalpia e entropia são relativas: compare diferenças. Defina o estado de referência (`set_reference_state` em Python, `set_reference_stateS` na maioria das outras interfaces) no início do programa e não o altere durante os cálculos. Uma instância `AbstractState` já criada não capta a mudança posterior. Opções: `IIR` (h = 200 kJ/kg, s = 1 kJ/kg/K, líquido saturado a 0 °C), `ASHRAE` (h = 0, s = 0 a -40 °C), `NBP` (h = 0, s = 0 no líquido saturado a 1 atm) e `DEF` (padrão do fluido).

Termos: coolprop set_reference_state enthalpy entropy AbstractState IIR ASHRAE NBP referência

## Fontes

- CoolProp/CoolProp `Web/coolprop/HighLevelAPI.rst#L390`: "The changing of the reference state should be part of the initialization of your program"
- CoolProp/CoolProp `Web/coolprop/LowLevelAPI.rst#L437`: "it **DOES NOT** pick up the change in the reference state."
- CoolProp/CoolProp `Web/coolprop/HighLevelAPI.rst#L394`: "* ``IIR``: h = 200 kJ/kg, s=1 kJ/kg/K at 0C saturated liquid"
- CoolProp/CoolProp `Web/coolprop/HighLevelAPI.rst#L395`: "* ``ASHRAE``: h = 0, s = 0 @ -40C saturated liquid"
- CoolProp/CoolProp `Web/coolprop/HighLevelAPI.rst#L396`: "* ``NBP``: h=0, s=0 for saturated liquid at 1 atmosphere"
- CoolProp/CoolProp `Web/coolprop/HighLevelAPI.rst#L397`: "* ``DEF``: Go back to the default reference state for the fluid"
