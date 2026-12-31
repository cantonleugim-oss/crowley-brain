---
fontes:
  - https://github.com/modelcontextprotocol/modelcontextprotocol | b01915d4bbce59b39f6 | ver LICENSE | 2026-12-31
---

# MCP stdio: stdout é só para o protocolo

No transporte stdio do MCP (2026-07-28), o servidor NÃO DEVE escrever em `stdout` nada que não seja mensagem MCP válida. Logs de qualquer tipo, inclusive informativos e de depuração, podem ir para `stderr`, e o cliente não deve presumir que saída em `stderr` indica erro. As mensagens são delimitadas por quebras de linha e não podem conter quebras de linha embutidas.

Termos: MCP stdio, stdout, stderr, logging, newline, JSON-RPC, transporte, log do servidor

## Fontes

- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/basic/transports/stdio.mdx#L18`: "The server **MUST NOT** write anything to its `stdout` that is not a valid MCP"
- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/basic/transports/stdio.mdx#L14`: "The server **MAY** write UTF-8 strings to `stderr` for any logging purposes"
- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/basic/transports/stdio.mdx#L17`: "**SHOULD NOT** assume `stderr` output indicates error conditions."
- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/basic/transports/stdio.mdx#L13`: "Messages are delimited by newlines, and **MUST NOT** contain embedded newlines."
