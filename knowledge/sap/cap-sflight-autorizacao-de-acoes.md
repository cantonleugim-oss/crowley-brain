---
fontes:
  - https://github.com/SAP-samples/cap-sflight | 91ebcaec1532f55a3a1 | Apache-2.0 | 2026-12-31
---

# SFLIGHT: padrão de autorização por papel e ação

No `TravelService` de exemplo, a entidade `Travel` usa `@restrict`:
- `authenticated-user`: só `READ`.
- `reviewer`: as ações `rejectTravel`, `acceptTravel` e `deductDiscount`.
- `processor` e `admin`: `*`.

O parâmetro de `deductDiscount` usa o tipo `Percentage`, restrito por `@assert.range: [1,100]`, e é `not null`.

Verificação: testar cada ação com cada papel, incluindo um usuário apenas autenticado.

Termos: cap-sflight, @restrict, bound actions, reviewer, processor, @assert.range, TravelService

## Fontes

- SAP-samples/cap-sflight `srv/travel-service.cds#L6`: "{ grant: 'READ', to: 'authenticated-user'},"
- SAP-samples/cap-sflight `srv/travel-service.cds#L7`: "{ grant: ['rejectTravel','acceptTravel','deductDiscount'], to: 'reviewer'},"
- SAP-samples/cap-sflight `srv/travel-service.cds#L8`: "{ grant: ['*'], to: 'processor'},"
- SAP-samples/cap-sflight `srv/travel-service.cds#L9`: "{ grant: ['*'], to: 'admin'}"
- SAP-samples/cap-sflight `srv/travel-service.cds#L15`: "action deductDiscount( percent: Percentage not null ) returns Travel;"
- SAP-samples/cap-sflight `srv/travel-service.cds#L20`: "type Percentage : Integer @assert.range: [1,100];"
