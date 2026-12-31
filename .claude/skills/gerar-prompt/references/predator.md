# O que existe no Predator

Atualizado em 2026-12-31. Windows 11, Claude Code, PowerShell e Git Bash, Python 3.11, Node 26, Docker dentro do WSL, `gh` autenticado.

## /crowley

- `MODO: análise`: especialistas em paralelo, integração e crítica; devolve um plano, não altera nada.
- `MODO: execução`: o PRIME confere premissas, planeja, delega aos agentes abaixo, aplica os portões e entrega verificado.

## Agentes

| Agente | Use para |
|---|---|
| dev-saas | API, dados, painel, autenticação, cobrança |
| infra-deploy | CI/CD, contêiner, observabilidade, deploy, retorno |
| agente-autonomo | agentes com ferramentas, memória, filas e passagem para humano |
| agente-evals | avaliação e teste adversarial de agentes |
| seguranca | autenticação, segredos, webhooks, entrada de terceiros |
| pesquisador-docs | confirmar API, versão e formato em fonte oficial |
| eng-cad | modelo paramétrico, desenho, STEP, STL, 3MF |
| eng-fea | análise estática, modal ou térmica |
| eng-revisor | revisão independente de cálculo e FEA |
| verificador | build, testes, lint e conferência item a item |

Papéis do Crowley, para análise e perspectiva: PRIME, ARCHITECT PRIME, BUILDER LEGION, KEEPER, SELF-HEALING, TEST STRATEGIST, GUARDIAN, MARKET ORACLE, DISSECADOR, VISIONARY, GROWTH, UX GOD, SKILL HUNTER, QUANT APEX.

Sem agente próprio ainda: SAP, tributação brasileira, foguetes, robótica, elétrica, química, física e quântica. Nesses temas, peça pesquisa com fonte e revisão independente.

## Ferramentas

- **build123d** (MCP): modelar, medir, validar e exportar CAD.
- **CalculiX** (MCP): resolver decks `.inp`. Não há gerador de malha instalado: o prompt precisa prever como a malha será obtida.
- **brain** (MCP): busca na base local de documentação com fonte. Hoje cobre só CAD (ezdxf e build123d).
- Código de terceiros só roda em contêiner sem acesso às pastas pessoais.

## Portões que o /crowley aplica

Teste executado com saída registrada; revisor diferente do autor; cálculo por segundo caminho com tolerância de 2%; causa raiz antes de correção; análise de perigos quando houver risco físico.

## Sempre dependem do usuário

Senhas, 2FA e chaves; qualquer gasto; publicar, enviar a terceiros ou mexer em produção; apagar dados; mesclar pull request.
