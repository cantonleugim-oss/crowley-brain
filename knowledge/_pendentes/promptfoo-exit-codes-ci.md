---
fontes:
  - https://github.com/promptfoo/promptfoo | bf22ee9a08e8c25be5e | MIT | 2026-12-31
pendencia: "Trata 100 como testes reprovados e 1 como execução quebrada; sonarqube.md:30 e splunk.md:83 alertam que o código de falha não basta, pois pode esconder erros de provider."
---

# Códigos de saída do promptfoo eval em CI

O limiar `PROMPTFOO_PASS_RATE_THRESHOLD` é a taxa mínima de aprovação e, se não definido, vale 100% (nenhuma falha permitida). Abaixo dele, o `promptfoo eval` sai com código diferente de zero: `100` por padrão, alterável com `PROMPTFOO_FAILED_TEST_EXIT_CODE`. Outros erros retornam `1`.

Atenção: a referência da CLI diz que também retorna `100` com pelo menos um caso falho, sem ressalvar um limiar menor. Já o guia do AWS CodeCommit apresenta o limiar como o critério de aprovação (ex.: 95). Para um limiar abaixo de 100%, teste na sua versão se falhas toleradas resultam em saída zero antes de confiar no gate.

No pipeline, trate `100` (testes reprovados) separadamente de `1` (execução quebrada).

Termos: exit code, CI, pass rate, threshold, código de saída, pipeline

## Fontes

- promptfoo/promptfoo `site/docs/usage/command-line.md#L1161`: "Set a minimum pass rate threshold (as a percentage). If not set, defaults to 100% (no failures allowed)"
- promptfoo/promptfoo `site/docs/integrations/aws-codecommit.md#L74`: "The CLI exits nonzero below its pass-rate threshold, which defaults to 100%."
- promptfoo/promptfoo `site/docs/usage/command-line.md#L187`: "The `eval` command will return exit code `100` when there is at least 1 test case failure or when the pass rate is below the threshold"
- promptfoo/promptfoo `site/docs/usage/command-line.md#L187`: "It will return exit code `1` for any other error."
- promptfoo/promptfoo `site/docs/usage/command-line.md#L187`: "The exit code for failed tests can be overridden with environment variable `PROMPTFOO_FAILED_TEST_EXIT_CODE`."
