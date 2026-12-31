# Resultados, 2026-12-31

4 casos por domínio, 3 repetições, sonnet, com web nas duas fases. "Depois" acrescenta só a busca local.

| Domínio | Fontes | Notas | Acerto antes → depois | Tokens de entrada | US$ por caso |
|---|---|---|---|---|---|
| claude-code | 5 | 8 | 97% → 100% | 39.171 → 46.714 | 0.064 → 0.056 |
| dev-ia | 2 | 9 | 100% → 100% | 28.738 → 43.979 | 0.056 → 0.041 |
| cad-fea | 4 | 17 | 89% → 100% | 43.334 → 55.665 | 0.079 → 0.057 |
| saas | 3 | 10 | 92% → 94% | 32.534 → 39.816 | 0.053 → 0.048 |
| calculo | 4 | 9 | 100% → 100% | 11.873 → 18.258 | 0.022 → 0.027 |
| sap | 5 | 8 | 98% → 100% | 21.219 → 41.164 | 0.041 → 0.049 |
| fiscal-br | 7 | 10 | 92% → 100% | 41.318 → 64.319 | 0.085 → 0.051 |
| aeroespacial | 6 | 10 | 97% → 100% | 37.156 → 40.364 | 0.064 → 0.053 |
| robotica-eletrica-mecanica | 5 | 10 | 89% → 100% | 37.078 → 51.975 | 0.070 → 0.057 |
| ciencias | 6 | 10 | 94% → 100% | 49.888 → 81.566 | 0.093 → 0.093 |
| lacuna | 0 | 0 | 100% → 100% | 8.550 → 22.586 | 0.016 → 0.033 |
| **Média dos dez** | 47 | 101 | 94.8% → 99.4% | 34.231 → 48.382 | 0.063 → 0.053 |

## Aceite

| Critério | Resultado |
|---|---|
| Custo fixo até +5% | atingido, no limite: +4,9% (65.283 tokens) |
| Recuperação de 80% por domínio | atingido: 90% a 100%. Em `fiscal-br` a medida é fraca, porque cada lei é um arquivo só |
| Acerto igual ou maior em todos | atingido na segunda rodada |
| Sem aumento de tokens de entrada | **não atingido** em nenhum domínio. A média subiu 41%; o custo por caso caiu 16% na média, em sete dos dez |
| Índice em até 60 s sem rede | atingido: 11 a 22 s |

## Leitura honesta

- O baseline com web já acertava 95%: a folga era pequena e parte do ganho cabe na variação entre repetições.
- A primeira rodada "depois" teve regressão em `claude-code` e `sap` (`rodadas/`). As correções foram gerais (trecho inteiro, ferramenta `abrir`), mas foram feitas depois de ver os erros dos casos não reservados. A retirada das versões antigas da especificação MCP ajudou diretamente um deles.
- Tempo não é comparável entre rodadas: a última rodou com a máquina ou a rede mais lentas.
- Skills e agentes não entram nesta medida; foram testados à parte com `fumaca_agentes.py` (7 de 7, uma tarefa curta cada).
