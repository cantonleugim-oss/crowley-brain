# O que existe no Predator

Atualizado em 2026-12-31. Notebook Windows com Claude Code. Versões de ferramentas: peça para conferir lá.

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
| cb-dev-ia:dev-ia | RAG, tool use, saída estruturada, cache e custo de LLM |
| cb-sap:sap-abap-cap | ABAP, RAP, CDS, CAP, Fiori, BTP e processos FI/CO/MM/SD/PP |
| cb-fiscal-br:fiscal-br | IBS, CBS, transição, NF-e, SPED, modelo contábil |
| cb-aeroespacial:eng-aeroespacial | delta-v, motor, trajetória, órbita, GNC, reentrada |
| cb-robotica-eletrica-mecanica:eng-robotica | ROS 2, cinemática, controle, MuJoCo, elementos de máquinas |
| cb-robotica-eletrica-mecanica:eng-eletrica | circuito, placa, acionamento, bateria, instalação |
| cb-ciencias:ciencia-quimica-fisica-quantica | química, física e computação quântica |

Skills de domínio, que o `/crowley` carrega sozinho: claude-code-agentes, dev-ia, cad-fea, saas-enterprise, calculo-verificado, sap-tecnico, sap-funcional, fiscal-br, foguetes, robotica-eletrica-mecanica, ciencias.

Papéis do Crowley, para análise e perspectiva: PRIME, ARCHITECT PRIME, BUILDER LEGION, KEEPER, SELF-HEALING, TEST STRATEGIST, GUARDIAN, MARKET ORACLE, DISSECADOR, VISIONARY, GROWTH, UX GOD, SKILL HUNTER, QUANT APEX.

## Ferramentas

- **build123d** (MCP): modelar, medir, validar e exportar CAD.
- **CalculiX** (MCP): resolver decks `.inp`. A malha sai do Gmsh (módulo Python), fora do MCP.
- **brain** (MCP): busca local em documentação com fonte e commit, nos dez domínios: agentes (LangGraph, MCP, Agent SDK), IA (cookbooks, promptfoo), CAD (ezdxf, build123d, BOSL2, OrcaSlicer), SaaS (Supabase, OWASP), cálculo (SciPy, SymPy, Pint), SAP (ABAP, CAP, BTP), fiscal (LC 214, LC 227, EC 132, NT 2025.002), foguetes (RocketPy, CEA, dymos, Basilisk, CoolProp), robótica (ROS 2, MoveIt, MuJoCo, Pinocchio) e ciências (RDKit, Cantera, OpenMM, PennyLane, Cirq, Qiskit).
- Fora da base, exige pesquisa ao vivo: configuração funcional SAP, SAP Notes, ICMS e ISS locais, potência elétrica, instalações, catálogos de fabricantes e normas pagas.
- Código de terceiros só roda em contêiner sem acesso às pastas pessoais.

## Portões que o /crowley aplica

Teste executado com saída registrada; revisor diferente do autor; cálculo por segundo caminho com tolerância de 2%; causa raiz antes de correção; análise de perigos quando houver risco físico.

## Sempre dependem do usuário

Senhas, 2FA e chaves; qualquer gasto; publicar, enviar a terceiros ou mexer em produção; apagar dados; mesclar pull request.
