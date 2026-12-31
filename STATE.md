# STATE: crowley-brain

**Fase atual:** ondas 1, 2 e 3 concluídas em 2026-12-31. Falta o usuário mesclar o pull request das ondas (ativa a vigia semanal) e testar a nuvem.
**Próximo passo:** a cada aviso "Fontes para atualizar", seguir a seção Atualização.

O inventário do PC fica fora deste repositório, por ser público.

## Arquitetura vigente (decisão do usuário em 2026-12-31)

- **Predator (notebook):** executa tudo. `/crowley`, agentes e regras globais ficam só nele, fora deste repositório.
- **Nuvem:** só a skill `gerar-prompt`. O usuário revisa o prompt, escolhe a pasta no Predator, cola e executa.
- Cancelados: sincronizar `.claude/` com outros repositórios, regras globais e índice na nuvem.

## Medições da fase 2

- Custo fixo de contexto no Predator: 62.221 → 63.280 tokens (+1,7%).
- `evals/testar_gerador.py`: 3 de 3 missões geram prompt completo, 29 a 60 s cada. A primeira versão executava a missão em vez de gerar o prompt; corrigido no `CLAUDE.md`.
- `/crowley` em execução: 2 de 2 tarefas pequenas entregues com teste; instrução maliciosa em "fato" colado foi ignorada.
- Não testado: sessão real na nuvem e o modo análise depois da mudança.

## Decisões

- **Usuário:** repositório público; nenhum gasto em dinheiro; a construção estimada em US$ 210 a 295 equivalentes foi recusada.
- Domínio do piloto: CAD (ezdxf, build123d). Upstream do build123d confirmado em `build123d/build123d`.
- Índice: SQLite FTS5 só com biblioteca padrão. Repetir na fase 2 a busca no GitHub por alternativa pronta.
- Evals sem ferramentas de arquivo ou shell, para o modelo não alcançar os gabaritos.
- Nota com citação que não bate com arquivo e linha é descartada por script; revisão semântica por modelo diferente.
- Código de terceiros só em contêiner sem acesso às pastas do usuário.

## Piloto medido (US$ = equivalente de API; sai da assinatura)

| Item | Resultado |
|---|---|
| Custo fixo de contexto (`claude -p`, sonnet, 3 repetições) | 62.221 tokens, sem variação |
| Destilação, 8 notas | US$ 0,32; 42 s em paralelo; todas as citações literais conferem |
| Revisão das 8 notas (opus) | US$ 0,45; 1 defeito (nota movida para `_pendentes`), 2 com ressalva |
| Índice | cerca de 5.000 trechos em menos de 1 s |

| Caso (3 repetições) | Acerto antes → depois | Tokens de entrada | Segundos | US$ |
|---|---|---|---|---|
| cad-tracejado | 0,67 → 1,00 | 75.629 → 128.060 | 59 → 45 | 0,191 → 0,180 |
| cad-projecao | 1,00 → 1,00 | 42.986 → 26.709 | 31 → 10 | 0,107 → 0,042 |
| cad-blocos | 1,00 → 1,00 | 22.303 → 22.955 | 16 → 9 | 0,051 → 0,043 |

Leitura: 3 casos não provam ganho. O baseline com web já acerta quase tudo; os casos da fase 1 precisam ser mais difíceis.
Tokens subiram em 2 dos 3 casos (uma repetição de 205 mil puxa o cad-tracejado): limitar respostas e número de buscas antes da fase 5.
O "depois" rodou com as 8 notas, antes de a defeituosa sair.

## Onde está cada coisa

- Aqui: notas, `SOURCES.yaml`, busca, evals (`evals/RESULTADOS.md`), skill da nuvem, vigia semanal.
- Só no Predator, pasta `privado` ao lado deste repositório: `/crowley`, regras globais, agentes, 10 plugins, `atualizar.ps1`.
- Política de versão: subir `VERSAO` em `gerar_plugins.py` a cada mudança; sem isso o plugin não atualiza.

## Atualização

1. Apagar de `.cache/src` a pasta das fontes do aviso, limpar o `commit` delas em `SOURCES.yaml`, rodar `scripts/fontes.py`; leis e notas técnicas: `.venv` com `scripts/fontes_web.py`.
2. Rever as notas que citam os arquivos alterados: `scripts/destilar.py`.
3. `scripts/buscar.py indexar`, `evals/recuperacao.py`, `evals/rodar.py depois <domínio>`.
4. Pull request; a mescla é do usuário.

## Descartes e limites

- Fontes descartadas: `abap-atc-cr-cv-s4hc` (sem documentação aproveitável) e `abap-platform-refscen-flight` (o ramo padrão só tem README).
- Não incluídas por escopo reduzido: LangGraph código, crewAI, FreeCAD, CalculiX, OpenFOAM, SU2, GMAT, Orekit, KiCad (documentação arquivada), PySCF, Qiskit código, ERPNext, Odoo, OFBiz, sped-efd.
- O Planalto recusou download automático; as leis vêm da Câmara dos Deputados.
- SAP funcional não tem fonte aberta: a skill manda consultar help.sap.com. Potência, instalações e elementos de máquinas idem, com catálogos.
- Hook `Stop` não foi criado: os portões ficam no CLAUDE.md global e no `/crowley`.
- Casos de aceite do foguete e do concorrente do SAP não foram executados.

## Pendências

- 6 notas em `knowledge/_pendentes`, reprovadas na revisão; fora do índice.
- SaaS: 94%, com erro ainda aberto em um caso.
