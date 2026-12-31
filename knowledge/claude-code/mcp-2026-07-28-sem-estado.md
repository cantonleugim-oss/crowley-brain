---
fontes:
  - https://github.com/modelcontextprotocol/modelcontextprotocol | b01915d4bbce59b39f6 | ver LICENSE | 2026-12-31
---

# MCP 2026-07-28: sem handshake nem sessões

A revisão 2026-07-28 do MCP remove o handshake `initialize`/`notifications/initialized` e o cabeçalho `Mcp-Session-Id`. Cada requisição leva versão do protocolo e capacidades do cliente em `_meta`. Servidores DEVEM implementar `server/discover`. Estado entre chamadas usa handles explícitos, criados pelo servidor e passados como argumentos de ferramenta. Também saem `ping` e `logging/setLevel`. Todo resultado passa a exigir `resultType`.

Termos: MCP stateless, initialize, Mcp-Session-Id, server/discover, protocolVersion, sem estado, Streamable HTTP, sessão

## Fontes

- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/changelog.mdx#L14`: "Make MCP stateless: remove the `initialize`/`notifications/initialized` handshake."
- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/changelog.mdx#L12`: "Remove protocol-level sessions and the `Mcp-Session-Id` header from the Streamable HTTP transport."
- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/changelog.mdx#L12`: "Servers that need cross-call state use explicit, server-minted handles passed as ordinary tool arguments"
- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/changelog.mdx#L16`: "Add `server/discover`: servers MUST implement this RPC"
- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/changelog.mdx#L20`: "Remove `ping`, `logging/setLevel`, and `notifications/roots/list_changed`."
- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/changelog.mdx#L26`: "All results now carry a required `resultType` field"
