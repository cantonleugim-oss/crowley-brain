---
fontes:
  - https://github.com/supabase/supabase | 18c714d4d54b7b7a6ac | Apache-2.0 | 2026-12-31
---

# RLS: UPDATE e dados de autorização

Em políticas de `UPDATE`, `using` decide quais linhas existentes podem ser alteradas e `with check` como a linha resultante pode ficar, o que impede, por exemplo, reatribuir `user_id` a outra pessoa. O `UPDATE` também exige uma política de `SELECT` correspondente; sem ela, não funciona como esperado.

Não baseie autorização em `user_metadata`: o próprio usuário autenticado pode alterar `raw_user_meta_data` com `supabase.auth.updateUser()`.

Termos: RLS, update policy, with check, using, user_metadata, app_metadata, autorização, JWT

## Fontes

- supabase/supabase `apps/docs/content/guides/database/postgres/row-level-security.mdx#L291`: "The `using` clause decides which existing rows can be updated. The `with check` clause decides what the resulting row is allowed to look like"
- supabase/supabase `apps/docs/content/guides/database/postgres/row-level-security.mdx#L291`: "which stops a user from reassigning `user_id` to someone else."
- supabase/supabase `apps/docs/content/guides/database/postgres/row-level-security.mdx#L305`: "To perform an `UPDATE` operation, a corresponding [`SELECT` policy](#select-policies) is required."
- supabase/supabase `apps/docs/content/guides/database/postgres/row-level-security.mdx#L675`: "`raw_user_meta_data` - can be updated by the authenticated user using the `supabase.auth.updateUser()` function."
