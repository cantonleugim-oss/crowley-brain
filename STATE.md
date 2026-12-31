# STATE: crowley-brain

**Fase atual:** 2 em 2026-12-31 (adiantada): gerador de prompts, `/crowley` executor, regras globais e busca local prontos. Falta o esqueleto de marketplace.
**Próximo passo:** fase 1 da onda 1 (casos, gabaritos, `evals/ACEITE.md`).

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

## Plano enxuto

Consumo da assinatura, em US$ equivalentes de API; não é cobrança. Teto: 80.

| Item | Antes | Agora |
|---|---|---|
| Notas por domínio | 30 | 10 |
| Casos de eval por domínio (3 repetições) | 8 | 4 |
| Por domínio | 16 a 20 | 6 a 7 (3 a 4 **não medidos**) |
| Dez domínios e esqueleto | 170 a 215 | 70 a 80 |
| Atualização semanal | modelo a cada mudança | GitHub Actions sem modelo; notas só sob pedido |
| Dois casos de aceite (seção 11) | incluídos | só sob pedido, fora do teto |

## Pendências

- Usuário: mesclar o pull request do gerador e testar uma sessão real na nuvem.
- Atualizar `references/predator.md` da skill sempre que um domínio ganhar agente ou base.
- Corrigir as 2 notas com ressalva (`ezdxf-blocos-explode-virtual`, `build123d-api-projecao-e-cores-depreciadas`) e a que está em `_pendentes`.
- `knowledge/SOURCES.yaml` ainda não existe; o piloto usa `knowledge/fontes-indice.json`.
