---
fontes:
  - https://github.com/supabase/supabase | 18c714d4d54b7b7a6ac | Apache-2.0 | 2026-12-31
---

# Auth no servidor: getClaims e proxy.ts

No servidor, proteja páginas e dados com `supabase.auth.getClaims()`; nunca confie em `supabase.auth.getSession()`, que lê a sessão do cookie sem revalidar. `getClaims()` verifica a assinatura a cada chamada: com chaves assimétricas, localmente com chaves públicas em cache; com segredo simétrico, chamando o servidor Auth.

Next.js 16 renomeou o arquivo para `proxy.ts`. No 15 ou anterior, `proxy.ts` nunca é chamado: use `middleware.ts`, senão as sessões não são renovadas.

Termos: getClaims, getSession, SSR, Next.js, proxy.ts, middleware, sessão, JWT

## Fontes

- supabase/supabase `apps/docs/content/guides/auth/server-side/creating-a-client.mdx#L329`: "Always use `supabase.auth.getClaims()` to protect pages and user data."
- supabase/supabase `apps/docs/content/guides/auth/server-side/creating-a-client.mdx#L331`: "It reads the session out of the cookie without revalidating it."
- supabase/supabase `apps/docs/content/guides/auth/server-side/creating-a-client.mdx#L333`: "On projects still using a symmetric secret, it calls the Auth server instead."
- supabase/supabase `apps/docs/content/guides/auth/server-side/creating-a-client.mdx#L246`: "On Next.js 15 and earlier, a `proxy.ts` file is never called, so sessions never refresh and users get signed out. Next.js renamed this file in version 16."
