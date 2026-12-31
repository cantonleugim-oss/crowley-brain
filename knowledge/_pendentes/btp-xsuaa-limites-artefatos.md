---
fontes:
  - https://github.com/SAP-docs/btp-cloud-platform | 418bcbff91cdf0bd43c | CC-BY-4.0 | 2026-12-31
pendencia: "citação não confere"
---

# XSUAA: limites de artefatos técnicos

Limites máximos do SAP Authorization and Trust Management Service:
- 2500 instâncias de serviço por subaccount.
- 1000 bindings e service keys, somados, por instância. O serviço rejeita tentativas de adicionar mais.
- Em `xs-security.json`: `attributes` 50, `role-collections` 250, `role-templates` 500, `scopes` 500 e `scopes` concedidos (granted) 250.
- Até 3 identity providers customizados para usuários de plataforma por global account.

Termos: XSUAA, limits, limites, xs-security.json, service bindings, service keys, role collections, scopes, service instances

## Fontes

- SAP-docs/btp-cloud-platform `docs/60-security/limits-for-technical-artifacts-of-the-sap-authorization-and-trust-management-service-6d3ef52.md#LNone`: "2500"
- SAP-docs/btp-cloud-platform `docs/60-security/limits-for-technical-artifacts-of-the-sap-authorization-and-trust-management-service-6d3ef52.md#LNone`: "1000"
- SAP-docs/btp-cloud-platform `docs/60-security/limits-for-technical-artifacts-of-the-sap-authorization-and-trust-management-service-6d3ef52.md#L15`: "The service rejects attempts to add more bindings or service keys."
- SAP-docs/btp-cloud-platform `docs/60-security/limits-for-technical-artifacts-of-the-sap-authorization-and-trust-management-service-6d3ef52.md#LNone`: "50"
- SAP-docs/btp-cloud-platform `docs/60-security/limits-for-technical-artifacts-of-the-sap-authorization-and-trust-management-service-6d3ef52.md#LNone`: "250"
- SAP-docs/btp-cloud-platform `docs/60-security/limits-for-technical-artifacts-of-the-sap-authorization-and-trust-management-service-6d3ef52.md#LNone`: "500"
- SAP-docs/btp-cloud-platform `docs/60-security/limits-for-technical-artifacts-of-the-sap-authorization-and-trust-management-service-6d3ef52.md#LNone`: "500"
- SAP-docs/btp-cloud-platform `docs/60-security/limits-for-technical-artifacts-of-the-sap-authorization-and-trust-management-service-6d3ef52.md#LNone`: "250"
- SAP-docs/btp-cloud-platform `docs/60-security/limits-for-technical-artifacts-of-the-sap-authorization-and-trust-management-service-6d3ef52.md#L158`: "It is possible to configure up to 3 custom identity providers for platform users in a global account."
