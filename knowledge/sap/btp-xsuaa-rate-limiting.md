---
fontes:
  - https://github.com/SAP-docs/btp-cloud-platform | 418bcbff91cdf0bd43c | CC-BY-4.0 | 2026-12-31
---

# XSUAA: rate limiting por subaccount

O SAP Authorization and Trust Management service limita requisições por subaccount. Em `/oauth/token`, até 60 requisições por segundo são executadas de imediato; acima disso são enfileiradas; muito acima, retorna HTTP 429. A resposta 429 por fila inclui o header `Retry-After`.

As APIs SCIM `/users` e `/groups` têm limite bem menor: 3 por segundo.

Os tokens têm validade longa e devem ser reutilizados pelo cliente OAuth.

Termos: XSUAA, rate limiting, oauth/token, HTTP 429, Retry-After, limite de requisições, subaccount

## Fontes

- SAP-docs/btp-cloud-platform `docs/60-security/rate-limiting-d203e2d.md#L9`: "rate limiting has been introduced. The limit is per subaccount."
- SAP-docs/btp-cloud-platform `docs/60-security/rate-limiting-d203e2d.md#L110`: "Up to 60 requests per second"
- SAP-docs/btp-cloud-platform `docs/60-security/rate-limiting-d203e2d.md#L132`: "The requests are queued and then executed."
- SAP-docs/btp-cloud-platform `docs/60-security/rate-limiting-d203e2d.md#L15`: "This response also contains the http `Retry-After` header"
- SAP-docs/btp-cloud-platform `docs/60-security/rate-limiting-d203e2d.md#L390`: "Up to 3 requests per second"
- SAP-docs/btp-cloud-platform `docs/60-security/rate-limiting-d203e2d.md#L7`: "These tokens are meant to be reused."
