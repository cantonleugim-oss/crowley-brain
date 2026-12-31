---
fontes:
  - https://github.com/supabase/supabase | 18c714d4d54b7b7a6ac | Apache-2.0 | 2026-12-31
---

# Pooler em transaction mode

Para funções serverless ou edge, use o shared pooler em transaction mode (porta `6543`). Ele não suporta prepared statements: desative-os na biblioteca de conexão. Estado de sessão se perde entre transações (`set`/`reset`, advisory locks de sessão, `listen`/`notify`, tabelas temporárias), e query pipelining não é suportado.

O dedicated pooler (PgBouncer, Pro ou superior) roda só em transaction mode, mas suporta prepared statements a partir do PgBouncer 1.21.

Termos: pooler, Supavisor, transaction mode, prepared statements, 6543, serverless, conexão, IPv4

## Fontes

- supabase/supabase `apps/docs/content/guides/database/connecting-to-postgres.mdx#L23`: "| A serverless or edge function                             | [Shared pooler, transaction mode](#pooler-transaction-mode)"
- supabase/supabase `apps/docs/content/guides/database/connecting-to-postgres.mdx#L85`: "in transaction mode. To avoid errors, turn them off in your connection library."
- supabase/supabase `apps/docs/content/guides/database/connecting-to-postgres.mdx#L142`: "Port `6543` reaches the dedicated pooler or the shared pooler in transaction mode, depending on the host."
- supabase/supabase `apps/docs/content/guides/database/connecting-to-postgres.mdx#L194`: "This covers `set` and `reset`, session-level advisory locks, `listen` and `notify`, and temporary tables."
- supabase/supabase `apps/docs/content/guides/database/connecting-to-postgres.mdx#L196`: "**Query pipelining** isn't supported"
- supabase/supabase `apps/docs/content/guides/database/connecting-to-postgres.mdx#L103`: "The dedicated pooler runs in transaction mode only."
- supabase/supabase `apps/docs/content/guides/database/connecting-to-postgres.mdx#L103`: "Unlike the shared pooler, it supports prepared statements on PgBouncer 1.21 and later."
