---
fontes:
  - https://github.com/modelcontextprotocol/modelcontextprotocol | b01915d4bbce59b39f6 | ver LICENSE | 2026-12-31
---

# MCP: erro de ferramenta vs. erro de protocolo

O MCP separa dois tipos de erro em ferramentas. Erros de protocolo tratam da estrutura da requisição (ferramenta desconhecida, requisição malformada), que o modelo tem menos chance de corrigir. Erros de execução, como falha de API ou validação de entrada (data em formato errado, valor fora da faixa), vão no resultado da ferramenta com `isError: true`, com feedback acionável para o modelo ajustar os parâmetros e tentar de novo.

Termos: isError, tool execution error, protocol error, JSON-RPC, erro de ferramenta, validação de entrada, self-correct

## Fontes

- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/server/tools.mdx#L749`: "**Protocol Errors** indicate issues with the request structure itself"
- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/server/tools.mdx#L767`: "**Tool Execution Errors** contain actionable feedback that language models can use to self-correct"
- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/server/tools.mdx#L769`: "Input validation errors (e.g., date in wrong format, value out of range)"
- modelcontextprotocol/modelcontextprotocol `docs/specification/2026-07-28/server/tools.mdx#L772`: "They are reported in tool results with `isError: true`:"
