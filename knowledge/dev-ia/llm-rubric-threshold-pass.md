---
fontes:
  - https://github.com/promptfoo/promptfoo | bf22ee9a08e8c25be5e | MIT | 2026-12-31
---

# llm-rubric: score baixo pode passar

Sem `threshold`, o PASS vem do booleano `pass` do juiz: `{ pass: true, score: 0 }` passa. Se o juiz omitir `pass`, qualquer score numérico finito maior que zero aprova, então crédito parcial passa. Com `threshold`, é preciso `score >= threshold` e, havendo veredito explícito, `pass` verdadeiro. Não há escala universal de 0 a 1 para rubricas customizadas. Se faltarem `pass` e `score`, a avaliação falha, e negar a asserção não transforma erro do grader em aprovação.

Termos: llm-rubric, threshold, score, pass, grader, avaliação por juiz

## Fontes

- promptfoo/promptfoo `site/docs/configuration/expected-outputs/model-graded/llm-rubric.md#L348`: "This means that without a `threshold`, a result like `{ pass: true, score: 0 }` will pass."
- promptfoo/promptfoo `site/docs/configuration/expected-outputs/model-graded/llm-rubric.md#L341`: "If the model omits `pass`, a finite numeric `score` determines the verdict: it must be greater than zero"
- promptfoo/promptfoo `site/docs/configuration/expected-outputs/model-graded/llm-rubric.md#L336`: "Promptfoo does not impose a universal 0–1 range on custom rubric scores. If the judge returns an explicit verdict, both that verdict and the threshold must pass."
- promptfoo/promptfoo `site/docs/configuration/expected-outputs/model-graded/llm-rubric.md#L342`: "If the model omits both fields, or supplies only an invalid score, grading fails. Negating the assertion does not turn a grader error into a pass."
