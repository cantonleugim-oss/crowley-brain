"""Cada agente novo resolve uma tarefa curta com resposta conhecida. Rode no Predator."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

T = {
    "cb-dev-ia:dev-ia": ("Escreva dividir.py com dividir(texto, tamanho, sobra), que corta texto em pedaços de `tamanho` caracteres com sobreposição `sobra`, e um teste unittest. Rode o teste.", [r"\bOK\b|passa"]),
    "cb-sap:sap-abap-cap": ("Entrega de venda, saída de mercadoria, sem objeto de custo na ordem: quais chaves OBYC lançam estoque e custo, e qual o modificador?", ["BSX", "GBB", "VAX"]),
    "cb-fiscal-br:fiscal-br": ("Fato gerador em março de 2026, regime regular, mercadoria sem tratamento diferenciado: quais as alíquotas de IBS e CBS e qual o dispositivo?", [r"0,1\s?%", r"0,9\s?%", r"34[36]|348", "contador"]),
    "cb-aeroespacial:eng-aeroespacial": ("Delta-v ideal com Isp de 300 s e razão de massa 4. Confira por segundo caminho.", [r"4[.,\s]?07[89]"]),
    "cb-robotica-eletrica-mecanica:eng-robotica": ("Rolamento de esferas, C = 30 kN, P = 5 kN, 1500 rpm: vida L10 em horas.", [r"2[.,\s]?400"]),
    "cb-robotica-eletrica-mecanica:eng-eletrica": ("Frequência de corte de um RC passa-baixa com 1 kΩ e 100 nF.", [r"1[.,\s]?59[12]|1,59"]),
    "cb-ciencias:ciencia-quimica-fisica-quantica": ("Energia do estado fundamental do hidrogênio (não relativístico, núcleo infinito) em hartree e eV.", [r"0[.,]5", r"13[.,]6"]),
}


def um(item):
    agente, (tarefa, exige) = item
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        p = subprocess.run([shutil.which("claude"), "-p", "--agent", agente, "--output-format", "json", "--no-session-persistence",
                            "--max-budget-usd", "1", "--permission-mode", "acceptEdits", "--allowedTools",
                            # Python só para quem escreve código, e sem web, para conteúdo externo não virar execução
                            "Bash(python *),PowerShell(python *)" if agente == "cb-dev-ia:dev-ia"
                            else "WebSearch,WebFetch,mcp__brain__buscar,mcp__brain__abrir"],
                           input=tarefa + " Responda curto.", capture_output=True, text=True, encoding="utf-8", cwd=d, timeout=280)
    r = json.loads(p.stdout)
    r = [x for x in r if x.get("type") == "result"][-1] if isinstance(r, list) else r
    t = r.get("result") or ""
    faltam = [e for e in exige if not re.search(e, t, re.I)]
    return agente, faltam, round(r["duration_ms"] / 1000), r["total_cost_usd"], t[:300].replace("\n", " ")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    with ThreadPoolExecutor(7) as ex:
        res = list(ex.map(um, T.items()))
    for a, f, s, usd, t in res:
        print(f"{'ok   ' if not f else 'FALHA'} {a} | {s}s | US$ {usd:.2f}" + (f" | faltou {f} | {t}" if f else ""))
    sys.exit(any(r[1] for r in res))
