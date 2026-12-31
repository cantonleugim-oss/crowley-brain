---
fontes:
  - https://github.com/supabase/supabase | 18c714d4d54b7b7a6ac | Apache-2.0 | 2026-12-31
---

# Queues: entrega e exposição ao cliente

O PGMQ anuncia entrega "exactly once" apenas dentro de um visibility timeout. `pop` apaga a mensagem ao retirá-la: se o consumidor não garantir o processamento, a semântica é at-most-once. `read` aceita o timeout em `sleep_seconds`; `archive` move para a tabela de arquivo e `delete` apaga de vez.

Ao expor filas pela Data API, além de RLS nas tabelas, conceda permissões nas funções de `pgmq_public`. Nunca exponha `postgres` nem `service_role` no cliente.

Termos: queues, pgmq, pgmq_public, visibility timeout, pop, fila, at-most-once, RLS

## Fontes

- supabase/supabase `apps/docs/content/guides/queues/pgmq.mdx#L10`: ""exactly once" delivery of messages to a consumer within a visibility timeout"
- supabase/supabase `apps/docs/content/guides/queues/pgmq.mdx#L289`: "utilization of pop() results in at-most-once delivery semantics if the consuming application does not guarantee processing of the message."
- supabase/supabase `apps/docs/content/guides/queues/api.mdx#L12`: "Retrieves the next available message and deletes it from the specified Queue."
- supabase/supabase `apps/docs/content/guides/queues/api.mdx#L58`: "with an optional "sleep_seconds" (visibility timeout)."
- supabase/supabase `apps/docs/content/guides/queues/api.mdx#L40`: "Archives a Message by moving it from the Queue table to the Queue's archive table."
- supabase/supabase `apps/docs/content/guides/queues/api.mdx#L49`: "Permanently deletes a Message from the specified Queue."
- supabase/supabase `apps/docs/content/guides/queues/quickstart.mdx#L105`: "you must grant the correct permissions to the `pgmq_public` database functions for each Data API role."
- supabase/supabase `apps/docs/content/guides/queues/quickstart.mdx#L139`: "You should never expose `postgres` and `service_role` roles client-side."
