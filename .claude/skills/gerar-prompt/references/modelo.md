# Modelo do prompt

Tamanho segue a missão: uma correção pontual cabe em 20 linhas; um produto ou sistema físico pode passar de 150.

```text
/crowley MODO: <execução, ou análise se o pedido for plano, pesquisa ou opinião>

PROJETO: <nome ou descrição da pasta que deve estar aberta; "pasta nova e vazia" se for do zero>

ORIGEM: gerar-prompt, <data>. Confira os itens [CONFERIR] no projeto antes de alterar qualquer coisa.

# Missão
<uma frase com o resultado observável>

## Contexto
<só o que quem executa não descobre lendo o projeto>

## Fatos confirmados
- <fato> (<URL>, consultado em <data>)

## Premissas
- <suposição> [CONFERIR: como verificar e o que fazer se for falsa]

## Restrições
- Fazer: <...>
- Não fazer: <...>
- Custo: <limite; na dúvida, zero>

## Etapas
1. <etapa> | agente: <nome> | entrega: <arquivo ou estado> | depende de: <etapa>

## Aceite
| # | Critério | Como verificar | Reprova se |
|---|---|---|---|

## Riscos
- <falha provável> → <prevenção ou plano de retorno>

## Parar e perguntar quando
- <condição objetiva>

## Relatório final
<o que o usuário precisa receber, com evidência de teste>
```

## O que torna o prompt forte

- **Resultado antes de método.** Fixe o que precisa ser verdade no fim; deixe o caminho aberto, salvo quando ele for exigência.
- **Aceite numérico e com fonte independente.** "Tensão abaixo de 120 MPa, conferida por fórmula fechada com até 2% de diferença" em vez de "peça resistente".
- **Primeira etapa sempre lê o estado real** e compara com as premissas.
- **Etapas independentes marcadas**, para rodarem em paralelo.
- **Maior risco primeiro**: a etapa que pode inviabilizar a missão vem antes das que dependem dela.
- **Limite do software declarado**: ensaio, fabricação, certificação, contador, advogado ou engenheiro responsável ficam fora do que o Predator pode concluir.
