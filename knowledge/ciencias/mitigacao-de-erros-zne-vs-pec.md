---
fontes:
  - https://github.com/Qiskit/documentation | 6fb5427fb15d41f7128 | Apache-2.0 (código), CC-BY-SA-4.0 (texto) | 2026-12-31
---

# Mitigação de erros: ZNE não garante ausência de viés; PEC cobra caro

A extrapolação para ruído zero (ZNE) mede o valor esperado em vários níveis de ruído e extrapola para o caso sem ruído. Ela costuma melhorar o resultado, mas não garante estimativa sem viés; portanto, um valor mitigado não deve ser tratado como exato. Com as configurações padrão descritas, são três fatores de ruído e custo de cerca de 3 vezes. Já o cancelamento probabilístico de erros (PEC) devolve uma estimativa sem viés, em geral com custo maior: o número extra de disparos cresce com o quadrado de um fator γ, que por sua vez cresce exponencialmente com a profundidade do circuito. Isso limita seu uso em circuitos profundos.

Termos: error mitigation, ZNE, PEC, unbiased estimate, sampling overhead, mitigação de erros, viés, custo de amostragem

## Fontes

- Qiskit/documentation `docs/guides/error-mitigation-and-suppression-techniques.mdx#L241`
- Qiskit/documentation `docs/guides/error-mitigation-and-suppression-techniques.mdx#L255`
- Qiskit/documentation `docs/guides/error-mitigation-and-suppression-techniques.mdx#L291`
- Qiskit/documentation `docs/guides/error-mitigation-and-suppression-techniques.mdx#L305`
