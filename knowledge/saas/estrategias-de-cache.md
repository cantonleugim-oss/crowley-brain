---
fontes:
  - https://github.com/donnemartin/system-design-primer | ae9bbd7b02d90b98662 | CC-BY-4.0 | 2026-12-31
---

# Cache-aside, write-through e write-behind

Cache-aside (lazy loading): a aplicação lê o cache e, em caso de miss, busca no banco e grava no cache. Os dados podem ficar desatualizados se o banco mudar; TTL ou write-through mitigam.

Write-through: o cache grava de forma síncrona no banco; a escrita é lenta, e um nó novo não tem as entradas até serem atualizadas.

Write-behind: grava no banco de forma assíncrona; há risco de perda de dados se o cache cair antes.

Termos: cache-aside, write-through, write-behind, TTL, stale, cache invalidation, lazy loading

## Fontes

- donnemartin/system-design-primer `README.md#L1231`: "Cache-aside is also referred to as lazy loading."
- donnemartin/system-design-primer `README.md#L1236`: "This issue is mitigated by setting a time-to-live (TTL) which forces an update of the cache entry, or by using write-through."
- donnemartin/system-design-primer `README.md#L1250`: "Cache synchronously writes entry to data store"
- donnemartin/system-design-primer `README.md#L1271`: "the new node will not cache entries until the entry is updated in the database."
- donnemartin/system-design-primer `README.md#L1289`: "There could be data loss if the cache goes down prior to its contents hitting the data store."
