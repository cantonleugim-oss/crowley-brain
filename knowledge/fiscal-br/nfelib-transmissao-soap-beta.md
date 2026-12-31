---
fontes:
  - https://github.com/akretion/nfelib | c157e4bd4396ac3a506 | MIT | 2026-12-31
---

# nfelib: transmissão SOAP ainda é BETA

Os clientes SOAP são BETA e a API pode mudar. Instalação: `pip install nfelib[soap]`. Em `NfeClient`, `ambiente="1"` é produção e `"2"` é homologação; no `NfseClient` (REST), `"2"` é produção restrita. CT-e tem autorização síncrona, mas ainda não tem cancelamento/eventos. Os módulos SOAP de BP-e, DC-e, NFGas e NFAg seguem o MOC e ainda não foram conferidos contra o WSDL nem em homologação. NF3e/NFCom e NF-e ABI não têm transmissão.

Termos: nfelib, SOAP, BETA, ambiente, NfeClient, NFS-e REST, homologation, transmissão

## Fontes

- akretion/nfelib `README.md#L262`: "Support status (**BETA**, API may change):"
- akretion/nfelib `README.md#L232`: "ambiente="2",                # 1=production, 2=homologation"
- akretion/nfelib `README.md#L192`: "ambiente="2",              # 1=production, 2=production restrita (homologation)"
- akretion/nfelib `README.md#L267`: "| CT-e | yes (synchronous) | not yet |"
- akretion/nfelib `README.md#L274`: "the WSDL nor in homologation yet. The GNRE WSDL is certificate-gated as well;"
- akretion/nfelib `README.md#L29`: "| **NF3e / NFCom** (energy / telecom) | yes | — | — |"
- akretion/nfelib `README.md#L34`: "| **NF-e ABI** (real estate sale) | yes | no | no |"
