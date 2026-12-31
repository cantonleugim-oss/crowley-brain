# Critérios de aceite

Gravados em 2026-12-31, antes da destilação das notas e do baseline.

| Critério | Limite |
|---|---|
| Custo fixo de contexto por sessão no Predator | até +5% sobre 62.221 tokens |
| Recuperação: fonte certa entre os 5 primeiros, 10 perguntas por domínio | 80% em cada domínio |
| Acerto depois x antes | maior ou igual em todos os domínios, melhor em ao menos um |
| Tokens de entrada por caso | sem aumento na média de cada domínio |
| Reconstrução do índice sem rede | até 60 s |

- 4 casos por domínio, 3 repetições, mesmo modelo (sonnet) e ferramentas de web nas duas fases; "depois" só acrescenta a busca local.
- O último caso de cada domínio é reservado: não serve para ajuste.
- Gabarito escrito por um modelo com evidência literal conferida por script e validado por outro modelo que resolve o caso pela fonte. Correção determinística.
- Diferença menor que a variação entre repetições não é ganho.
- Limite conhecido: os gabaritos vêm da mesma documentação que entra no índice. O teste mede se a base entrega o fato certo, não se a documentação está certa.
- `sap-pedido-a-contabilizacao` e `lacuna` cobrem temas fora da base.
