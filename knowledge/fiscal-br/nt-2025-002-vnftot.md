---
fontes:
  - https://cgibs.gov.br/upload/arquivos/202612/18063654-acesse-a-nt-2025-002-v1-61-rtc-nf-e-ibs-cbs-is-atc-16-cgibs-e-rfb-1.pdf | sha256:acb4931cadff | texto oficial (Lei 9.610/1998, art. 8º) | 2026-12-31
---

# NT 2025.002: vNFTot e as datas de 2027

`vNFTot` (W60) é o total da NF-e com IBS/CBS/IS, distinto de `vNF` (W16). O IS é "por fora" e deve ser somado ao total da nota. As regras W60-05 (`vNFTot` obrigatório quando há `IBSCBSTot`, rejeição 1004) e W60-10 (`vNFTot` igual à soma dos `vItem`, rejeição 1094) têm homologação em 29/03/2027 e produção em 26/04/2027. Não as trate como já ativas em 2026.

Termos: vNFTot, W60, IBSCBSTot, total da NF-e, invoice total, Imposto Seletivo, vItem, 2027

## Fontes

- nt-2025-002-nfe-v1-61 `texto.md#L1915`: "355.30 W60 vNFTot Valor total da NF-e com IBS / CBS / IS E W01 N 0-1 13v2"
- nt-2025-002-nfe-v1-61 `texto.md#L1863`: "O IS é “por fora”, portanto seu valor deve ser adicionado ao"
- nt-2025-002-nfe-v1-61 `texto.md#L5424`: "- vNFTot não informado."
- nt-2025-002-nfe-v1-61 `texto.md#L5431`: "- O total geral do DFe (tag: vNFTot) deverá ser a soma do total dos itens (vItem, tag"
- nt-2025-002-nfe-v1-61 `texto.md#L5434`: "Observação 1: Implementação em Homologação em 29/03/2027."
- nt-2025-002-nfe-v1-61 `texto.md#L5435`: "Observação 2: Implementação em Produção em 26/04/2027."
