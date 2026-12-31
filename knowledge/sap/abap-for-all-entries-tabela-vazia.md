---
fontes:
  - https://github.com/SAP-samples/abap-cheat-sheets | b788ac7aba759c26246 | Apache-2.0 | 2026-12-31
---

# FOR ALL ENTRIES com tabela interna vazia lê tudo

A cheat sheet considera `FOR ALL ENTRIES` obsoleto (deprecated). Se a tabela interna estiver vazia, a condição `WHERE` inteira é ignorada e o `SELECT` retorna todas as linhas da tabela do banco, sem duplicatas. O resultado tem semântica `DISTINCT` implícita, o que pode esconder problemas de dados.

Verificação: todo uso exige checar explicitamente se a tabela está vazia antes do `SELECT`. A recomendação é usar alternativas modernas do ABAP SQL, com a tabela interna como fonte do `SELECT`.

Termos: FOR ALL ENTRIES, ABAP SQL, empty internal table, tabela interna vazia, full table read, DISTINCT, deprecated

## Fontes

- SAP-samples/abap-cheat-sheets `03_ABAP_SQL.md#L1143`: "Note that this addition is considered deprecated."
- SAP-samples/abap-cheat-sheets `03_ABAP_SQL.md#L1144`: "Additionally, the result set has implicit `DISTINCT` semantics"
- SAP-samples/abap-cheat-sheets `03_ABAP_SQL.md#L1145`: "the entire `WHERE` condition is ignored, and the statement returns every row from the database table"
- SAP-samples/abap-cheat-sheets `03_ABAP_SQL.md#L1147`: "requires an explicit check for emptiness on the internal table before the `SELECT` statement"
- SAP-samples/abap-cheat-sheets `03_ABAP_SQL.md#L1148`: "it is advisable to use modern ABAP SQL alternatives that incorporate internal tables as sources"
