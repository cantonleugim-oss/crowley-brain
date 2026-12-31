---
fontes:
  - https://github.com/OWASP/CheatSheetSeries | 0be0d90458d2123686a | CC-BY-SA-4.0 | 2026-12-31
---

# Webhooks: replay, duplicatas e ordem

Assinatura válida não impede reprocessar uma entrega capturada. Quando o protocolo oferecer, rejeite timestamps autenticados fora de uma tolerância pequena e guarde os IDs de evento processados durante o período de retentativas. Compare assinaturas em tempo constante. A uma duplicata autenticada já enfileirada de forma durável ou processada, responda `200` sem repetir efeitos. Não presuma ordem de entrega.

Verificação: entregue o mesmo evento duas vezes e confirme um único processamento.

Termos: webhook, replay attack, idempotency, HMAC, event ID, assinatura, duplicado, ordem

## Fontes

- OWASP/CheatSheetSeries `cheatsheets/Webhook_Security_Cheat_Sheet.md#L88`
- OWASP/CheatSheetSeries `cheatsheets/Webhook_Security_Cheat_Sheet.md#L91`
- OWASP/CheatSheetSeries `cheatsheets/Webhook_Security_Cheat_Sheet.md#L100`
- OWASP/CheatSheetSeries `cheatsheets/Webhook_Security_Cheat_Sheet.md#L48`
- OWASP/CheatSheetSeries `cheatsheets/Webhook_Security_Cheat_Sheet.md#L101`
- OWASP/CheatSheetSeries `cheatsheets/Webhook_Security_Cheat_Sheet.md#L103`
- OWASP/CheatSheetSeries `cheatsheets/Webhook_Security_Cheat_Sheet.md#L184`
