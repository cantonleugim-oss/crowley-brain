---
fontes:
  - https://github.com/OWASP/CheatSheetSeries | 0be0d90458d2123686a | CC-BY-SA-4.0 | 2026-12-31
---

# Multi-tenant: contexto em conexão e cache

Com conexões reaproveitadas, um contexto de tenant guardado na sessão do banco pode ser herdado pela requisição seguinte. Restrinja-o à transação, restabeleça-o em cada uma e falhe fechado se estiver ausente ou inválido. Requisições comuns de um tenant não devem usar conexão privilegiada. Inclua o identificador do tenant nas chaves de cache cujo valor ou autorização varie por tenant.

Verificação: com dois tenants em conexões reutilizadas, prove que o segundo não observa o contexto do primeiro.

Termos: multi-tenant, tenant isolation, connection pool, RLS, cache key, inquilino, isolamento

## Fontes

- OWASP/CheatSheetSeries `cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md#L128`
- OWASP/CheatSheetSeries `cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md#L131`
- OWASP/CheatSheetSeries `cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md#L132`
- OWASP/CheatSheetSeries `cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md#L121`
- OWASP/CheatSheetSeries `cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md#L186`
- OWASP/CheatSheetSeries `cheatsheets/Multi_Tenant_Security_Cheat_Sheet.md#L148`
