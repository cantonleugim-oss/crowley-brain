---
fontes:
  - https://github.com/obra/superpowers | 522986dabe61efd8bee | MIT | 2026-12-31
---

# Critério de conclusão: evidência fresca

A skill `verification-before-completion` do superpowers exige rodar o comando que prova a afirmação, ler a saída inteira, checar o exit code e só então declarar sucesso. Linter limpo não prova build: o build exige exit 0. Correção de bug exige testar o sintoma original. Relato de "success" de um agente não basta: confira o diff no controle de versão.

Termos: verification before completion, evidence, exit code, subagent report, verificação, concluído, testes, diff

## Fontes

- obra/superpowers `skills/verification-before-completion/SKILL.md#L29`: "3. READ: Full output, check exit code, count failures"
- obra/superpowers `skills/verification-before-completion/SKILL.md#L44`: "| Build succeeds | Build command: exit 0 | Linter passing, logs look good |"
- obra/superpowers `skills/verification-before-completion/SKILL.md#L45`: "| Bug fixed | Test original symptom: passes | Code changed, assumed fixed |"
- obra/superpowers `skills/verification-before-completion/SKILL.md#L47`: "| Agent completed | VCS diff shows changes | Agent reports "success" |"
