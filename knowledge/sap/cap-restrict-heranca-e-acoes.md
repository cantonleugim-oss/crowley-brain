---
fontes:
  - https://github.com/capire/docs | 892e344311df5f71cd8 | Apache-2.0 | 2026-12-31
---

# CAP @restrict: substituição, combinação e ações

- Privilégios do mesmo `@restrict` combinam em OR: basta um ser atendido.
- Entre níveis da hierarquia (serviço, entidade, ação), todas as checagens precisam passar (AND).
- Um `@restrict` explícito na entidade de serviço substitui o herdado da entidade de banco; não soma.
- Propriedades não suportadas são ignoradas pelo runtime. Em ações (bound ou unbound) e funções, `grant` é removido implicitamente, como se fosse `'*'`.

Termos: @restrict, @requires, authorization, autorização, projection, inheritance, bound actions, CAP

## Fontes

- capire/docs `guides/security/authorization.md#L234`: "A request passes such a restriction **if at least one of the privileges is met**."
- capire/docs `guides/security/authorization.md#L288`: "**all authorization checks of the hierarchy need to be passed** (logical AND)."
- capire/docs `guides/security/authorization.md#L328`: "An explicit restriction defined on a service entity *replaces* inherited restrictions"
- capire/docs `guides/security/authorization.md#L273`: "Unsupported privilege properties are ignored by the runtime."
- capire/docs `guides/security/authorization.md#L273`: "the `grant` property is implicitly removed (assuming `grant: '*'` instead)"
