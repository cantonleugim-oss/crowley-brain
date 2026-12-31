---
fontes:
  - https://github.com/supabase/supabase | 18c714d4d54b7b7a6ac | Apache-2.0 | 2026-12-31
---

# Views ignoram RLS por padrão

No Supabase, uma view ignora RLS por padrão, porque normalmente é criada pelo usuário `postgres` e nasce com `security definer`. Uma view sobre tabela protegida entrega todas as linhas que as políticas deveriam reter. No Postgres 15 ou superior, use `security_invoker = true` para que a view obedeça às políticas das tabelas de origem quando chamada por `anon` e `authenticated`.

Verificação: revise cada view com o mesmo cuidado dado a uma tabela.

Termos: RLS, view, security_invoker, security definer, Postgres 15, políticas, bypass, visão

## Fontes

- supabase/supabase `apps/docs/content/guides/database/postgres/row-level-security.mdx#L107`: "Views bypass RLS by default because they are usually created with the `postgres` user."
- supabase/supabase `apps/docs/content/guides/database/postgres/row-level-security.mdx#L107`: "A view over a protected table hands out every row its policies were meant to withhold"
- supabase/supabase `apps/docs/content/guides/database/postgres/row-level-security.mdx#L619`: "In Postgres 15 and above, make a view obey the RLS policies of its underlying tables when invoked by `anon` and `authenticated` by setting `security_invoker = true`."
