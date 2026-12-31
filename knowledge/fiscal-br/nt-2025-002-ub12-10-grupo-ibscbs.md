---
fontes:
  - https://cgibs.gov.br/upload/arquivos/202612/18063654-acesse-a-nt-2025-002-v1-61-rtc-nf-e-ibs-cbs-is-atc-16-cgibs-e-rfb-1.pdf | sha256:acb4931cadff | texto oficial (Lei 9.610/1998, art. 8º) | 2026-12-31
---

# NT 2025.002: UB12-10 e o grupo IBSCBS

A UB12-10 rejeita (1115) item sem o grupo `det/imposto/IBSCBS`, com duas exceções:

1. NF-e de devolução (`finNFe=4`) ou complementar (`finNFe=2`) que referencia NF-e emitida antes de 2027. Na devolução, a chave pode estar no cabeçalho (`NFref`) ou no item (`DFeReferenciado`).
2. Item com `cProdANP` informado e produto presente na Tabela de Combustíveis Sujeitos à Tributação Monofásica.

A regra prevê homologação para emissão a partir de 01/07/2026 com CRT 3, e produção como implementação futura. O histórico da versão 1.51, porém, traz 03/08/2026 no cronograma da UB12-10. Como o texto diverge, confirme no portal a situação em produção antes de afirmar que há rejeição.

A falta de rejeição não torna o preenchimento facultativo: a NT diz que ele permanece obrigatório conforme a legislação. Simples Nacional e MEI ficam para NT futura.

Termos: NT 2025.002, UB12-10, rejeição 1115, IBSCBS group, NF-e, devolução, complementary invoice, cProdANP, monofásico

## Fontes

- nt-2025-002-nfe-v1-61 `texto.md#L2815`: "Obrig. 1115 Rejeição: Grupo IBSCBS não informado [nItem: 999]"
- nt-2025-002-nfe-v1-61 `texto.md#L2801`: "Exceção 1: Não se aplica à NFe de devolução de mercadorias (tag: finNFe = 4) ou NFe"
- nt-2025-002-nfe-v1-61 `texto.md#L2802`: "complementar (tag: finNFe = 2) que referencia NFe com data de emissão anterior a"
- nt-2025-002-nfe-v1-61 `texto.md#L2807`: "Exceção 2: Não se aplica caso informado campo cProdANP (id: LA02) e produto está"
- nt-2025-002-nfe-v1-61 `texto.md#L2808`: "presente na Tabela de Combustíveis Sujeitos à Tributação Monofásica (coluna"
- nt-2025-002-nfe-v1-61 `texto.md#L2810`: "Observação 1: implementação em homologação para NFe com data de emissão maior"
- nt-2025-002-nfe-v1-61 `texto.md#L2812`: "Observação 2: implementação futura para produção."
- nt-2025-002-nfe-v1-61 `texto.md#L241`: "1.51 Alteração do cronograma de implantação das regras de validação UB12-10 Até 03/08/2026 03/08/2026"
- nt-2025-002-nfe-v1-61 `texto.md#L366`: "exigido por regra de validação, porém permanece"
- nt-2025-002-nfe-v1-61 `texto.md#L372`: "As orientações para CRT=1-Simples Nacional, CRT=2-Simples Nacional-Excesso de Sublimite,"
