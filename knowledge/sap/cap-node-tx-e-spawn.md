---
fontes:
  - https://github.com/capire/docs | 892e344311df5f71cd8 | Apache-2.0 | 2026-12-31
---

# CAP Node.js: cds.tx(req) obsoleto; uso de cds.spawn

`cds.tx(req)` em handlers era necessário antes da release 5; ainda funciona, mas não é mais exigido nem recomendado.

Para tarefas em segundo plano, `cds.spawn()` roda a função em uma continuação separada, com uma nova transação raiz por execução. Aceita `every` ou `after`. Por padrão, herda de `cds.context` todos os valores exceto `timestamp`, inclusive usuário e tenant.

Armadilha: todas as operações assíncronas dentro do callback precisam de `await`, senão o tratamento de transação não funciona corretamente.

Termos: cds.tx, cds.spawn, srv.tx(req), background job, transaction, transação, context propagation

## Fontes

- capire/docs `node.js/cds-tx.md#L470`: "Prior to release 5, you always had to write application code like that"
- capire/docs `node.js/cds-tx.md#L479`: "This still works but is not required **nor recommended** anymore."
- capire/docs `node.js/cds-tx.md#L456`: "constructing a new root transaction `tx` per run using `cds.tx()`"
- capire/docs `node.js/cds-tx.md#L462`: "By default, the nested context inherits all values except `timestamp` from `cds.context`"
- capire/docs `node.js/cds-tx.md#L426`: "all asynchronous operations inside the callback function must be awaited."
