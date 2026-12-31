"""Roda casos de eval com `claude -p` e corrige de forma determinística.

  python evals/rodar.py antes|depois [domínio ...]

"antes" e "depois" usam o mesmo modelo, prompt e ferramentas; "depois" só acrescenta a busca local.
Sem ferramentas de arquivo ou shell, para o modelo não alcançar os gabaritos.
"""
import json
import re
import shutil
import statistics as st
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MODELO, PARALELO, TETO_USD, LIMITE_S = "sonnet", 14, "1.50", 240


def igual(esperado, obtido):
    if isinstance(esperado, bool) or isinstance(obtido, bool):
        return esperado is obtido
    if isinstance(esperado, (int, float)):
        try:
            return abs(float(re.sub(r"^[A-Za-z ]+", "", str(obtido))) - esperado) <= 0.02 * abs(esperado)
        except (TypeError, ValueError):
            return False
    def norm(s):
        s = re.sub(r"\(.*\)$", "", str(s).strip()).lower()
        versao = re.fullmatch(r"v?(\d+(?:\.\d+)+)", s)
        return versao[1] if versao else s.split(".")[-1]

    return norm(esperado) == norm(obtido)


def ultimo_json(texto):
    for bloco in reversed(re.findall(r"\{[^{}]*\}", texto or "")):
        try:
            return json.loads(bloco)
        except json.JSONDecodeError:
            pass
    return {}


def rodar(caso, fase, rep, vazio):
    servidores = {}
    if fase == "depois":
        servidores = {"brain": {"command": sys.executable, "args": [str(RAIZ / "scripts/buscar.py"), "mcp"]}}
    cmd = [
        shutil.which("claude"), "-p", "--model", MODELO, "--output-format", "json",
        "--no-session-persistence", "--max-budget-usd", TETO_USD, "--tools", "WebSearch,WebFetch",
        "--allowedTools", "WebSearch,WebFetch,mcp__brain__buscar,mcp__brain__abrir",
        "--strict-mcp-config", "--mcp-config", json.dumps({"mcpServers": servidores}),
    ]
    formato = "\n\nTermine com um único objeto JSON, sem aninhamento, com as chaves: " + ", ".join(caso["gabarito"])
    r = {"caso": caso["id"], "rep": rep, "acerto": 0.0}
    t = time.time()
    try:
        p = subprocess.run(cmd, input=caso["prompt"] + formato, capture_output=True, text=True,
                           encoding="utf-8", cwd=vazio, timeout=LIMITE_S)
        d = json.loads(p.stdout)
        if isinstance(d, list):
            d = [x for x in d if x.get("type") == "result"][-1]
    except (subprocess.TimeoutExpired, json.JSONDecodeError) as e:
        return r | {"erro": type(e).__name__, "seg": round(time.time() - t, 1)}
    u, resp = d.get("usage", {}), ultimo_json(d.get("result"))
    certos = {k: igual(v, resp.get(k)) for k, v in caso["gabarito"].items()}
    return r | {
        "acerto": sum(certos.values()) / len(certos), "campos": certos, "resposta": resp,
        "seg": round(time.time() - t, 1), "turnos": d.get("num_turns"), "usd": d.get("total_cost_usd"),
        "tok_entrada": sum(u.get(k, 0) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")),
        "tok_saida": u.get("output_tokens"), "erro": d.get("subtype") if d.get("is_error") else None,
    }


def main():
    fase, reps = sys.argv[1], 3
    assert fase in ("antes", "depois")
    dominios = sys.argv[2:] or sorted(p.parent.name for p in (RAIZ / "evals").glob("*/casos.json") if p.parent.name != "piloto")
    casos = {d: json.loads((RAIZ / "evals" / d / "casos.json").read_text("utf-8")) for d in dominios}
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as vazio, ThreadPoolExecutor(PARALELO) as ex:
        fut = {d: [ex.submit(rodar, c, fase, i, vazio) for i in range(reps) for c in cs] for d, cs in casos.items()}
        res = {d: [f.result() for f in fs] for d, fs in fut.items()}
    print("domínio | acerto (por repetição) | tokens entrada | seg | US$ | erros")
    for d, r in res.items():
        (RAIZ / "evals" / d / f"resultado-{fase}.json").write_text(json.dumps(r, indent=1, ensure_ascii=False), "utf-8", newline="\n")
        m = lambda k: st.mean([x.get(k) or 0 for x in r])
        por_rep = [round(st.mean([x["acerto"] for x in r if x["rep"] == i]), 2) for i in range(reps)]
        print(f"{d} | {m('acerto'):.2f} {por_rep} | {m('tok_entrada'):.0f} | {m('seg'):.0f} | {m('usd'):.3f} | "
              f"{sum(bool(x.get('erro')) for x in r)}")
    print(f"total US$ {sum(x.get('usd') or 0 for r in res.values() for x in r):.2f}")


if __name__ == "__main__":
    main()
