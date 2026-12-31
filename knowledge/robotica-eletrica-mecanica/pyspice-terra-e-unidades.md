---
fontes:
  - https://github.com/PySpice-org/PySpice | fe08718d5a1a9af9457 | GPL-3.0 | 2026-12-31
---

# Simulação SPICE com PySpice: terra e unidades

Antes de simular um circuito via PySpice, confirme que ele tem um nó de referência (terra): segundo o manual do Ngspice, citado no FAQ, isso é obrigatório. Não trate a API de unidades como prova de consistência dimensional: o próprio projeto avisa que ela está em desenvolvimento e pode ter falhas ou lacunas. Se trocar o simulador para Xyce, não presuma compatibilidade total com SPICE; modelos de dispositivos fornecidos por fabricantes podem precisar de adaptação.

Termos: PySpice Ngspice SPICE ground node nó terra units unidades Xyce simulação de circuitos

## Fontes

- PySpice-org/PySpice `doc/sphinx/source/faq.rst#L49`
- PySpice-org/PySpice `doc/sphinx/source/faq.rst#L43`
- PySpice-org/PySpice `doc/sphinx/source/faq.rst#L155`
- PySpice-org/PySpice `doc/sphinx/source/faq.rst#L157`
