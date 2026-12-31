---
fontes:
  - https://github.com/SAP-samples/abap-cheat-sheets | b788ac7aba759c26246 | Apache-2.0 | 2026-12-31
---

# RAP EML: preencha %cid em operações de criação

`%cid` é um ID de conteúdo, identificador preliminar usado especialmente quando a chave da instância ainda não foi determinada. `%cid_ref` refere-se a ele, por exemplo num update na mesma requisição.

Armadilhas:
- Preencha `%cid` mesmo sem precisar da referência.
- O ID só vale dentro de uma requisição EML, e deve ser único nela.
- `AUTO FILL CID` cria o `%cid` automaticamente, mas então não é possível referenciá-lo em operações seguintes.

Termos: EML, RAP, %cid, %cid_ref, AUTO FILL CID, content ID, criar instância

## Fontes

- SAP-samples/abap-cheat-sheets `08_EML_ABAP_for_RAP.md#L812`: "Content IDs are used as a unique and preliminary identifier for"
- SAP-samples/abap-cheat-sheets `08_EML_ABAP_for_RAP.md#L825`: "Note: You should always fill `%cid` even if not"
- SAP-samples/abap-cheat-sheets `08_EML_ABAP_for_RAP.md#L826`: "needed. The specified content ID is only valid within one ABAP"
- SAP-samples/abap-cheat-sheets `08_EML_ABAP_for_RAP.md#L827`: "However, if you use this addition, you cannot refer to `%cid` in subsequent operations."
- SAP-samples/abap-cheat-sheets `08_EML_ABAP_for_RAP.md#L1382`: ""Specify %cid even if not used or of interest; it must be unique within a request"
