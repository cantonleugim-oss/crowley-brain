---
fontes:
  - https://github.com/supabase/supabase | 18c714d4d54b7b7a6ac | Apache-2.0 | 2026-12-31
---

# Secret key nem sempre ignora RLS

Para tarefas administrativas que precisam ignorar RLS, use uma secret key, que autoriza pelo papel `service_role` (com `bypassrls`). A chave JWT `service_role` é a alternativa legada. Nunca exponha a secret key no navegador ou a clientes.

Armadilha: a secret key só ignora RLS quando a requisição não leva token de acesso de usuário. Se levar, vale a RLS do usuário logado, mesmo com o cliente inicializado com a secret key.

Termos: secret key, service_role, bypassrls, RLS, chave secreta, access token, admin

## Fontes

- supabase/supabase `apps/docs/content/guides/database/postgres/row-level-security.mdx#L830`: "A secret key authorizes access through the `service_role` Postgres role, which has the `bypassrls` attribute. Never use a secret key in the browser or expose it to customers."
- supabase/supabase `apps/docs/content/guides/database/postgres/row-level-security.mdx#L832`: "The JWT-based `service_role` key is a legacy alternative. Prefer a secret key where possible."
- supabase/supabase `apps/docs/content/guides/database/postgres/row-level-security.mdx#L836`: "A secret key bypasses RLS only when the request carries no user access token."
