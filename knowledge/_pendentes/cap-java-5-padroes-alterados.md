---
fontes:
  - https://github.com/capire/docs | 892e344311df5f71cd8 | Apache-2.0 | 2026-12-31
pendencia: "Omite que DefaultOutboxOrdered (mensageria) segue ordenado; a mudança atinge outboxes customizados. Lista só 2 de 9 padrões alterados, sem avisar (ex.: enforceTransactional)."
---

# CAP Java 5.0: padrões e requisitos que mudaram

Ao migrar de CAP Java 4.9 para 5.0, atualize os requisitos mínimos, obrigatórios também para aplicações existentes:
- Java/JDK 21 (JDK 17 não atende).
- Spring Boot 4.1.
- BTP Security Library (XSUAA) 4.0.0.
- Maven 3.9.14.

Padrões alterados:
- `cds.security.authentication.mode` passa de `model-strict` para `model-relaxed`: só exige autenticação em endpoints protegidos por `@requires` ou `@restrict`. Revise endpoints sem anotação.
- Outbox processa entradas em paralelo por padrão; `ordered: true` restaura o processamento ordenado.

Projetos novos usam JDK 25 por padrão.

Termos: CAP Java 5.0, migration, migração, model-relaxed, authentication mode, outbox ordered, JDK 21, Spring Boot 4.1, Maven

## Fontes

- capire/docs `java/migration.md#L96`: "| Java / JDK | 21 |"
- capire/docs `java/migration.md#L97`: "| Spring Boot | 4.1 |"
- capire/docs `java/migration.md#L98`: "| XSUAA (BTP Security Library) | 4.0.0 |"
- capire/docs `java/migration.md#L99`: "| Maven | 3.9.14 |"
- capire/docs `java/migration.md#L114`: "Authentication mode now defaults to `model-relaxed`, which only enforces authentication for endpoints protected via `@requires` or `@restrict`."
- capire/docs `java/migration.md#L110`: "Outbox instances now process entries in parallel by default. Set to `true` to restore ordered, single-threaded processing."
- capire/docs `java/migration.md#L198`: "The default JDK version for new CAP Java projects is now JDK **25**. The minimum required JDK version is now **21**."
