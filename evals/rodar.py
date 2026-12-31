"""Roda casos de eval com `claude -p` e corrige de forma determinística.

  python evals/rodar.py evals/piloto/casos.json antes|depois [repetições]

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
MODELO, PARALELO, TETO_USD, LIMITE_S = "sonnet", 9, "1.50", 240


def igual(esperado, obtido):
    if isinstance(esperado, bool) or isinstance(obtido, bool):
        return esperado is obtido
    if isinstance(esperado, (int, float)):
        try:
            return abs(float(obtido) - esperado) <= 0.02 * abs(esperado)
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
        "--allowedTools", "WebSearch,WebFetch,mcp__brain__buscar",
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
    arq, fase = Path(sys.argv[1]), sys.argv[2]
    assert fase in ("antes", "depois")
    reps = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    casos = json.loads(arq.read_text("utf-8"))
    with tempfile.TemporaryDirectory() as vazio, ThreadPoolExecutor(PARALELO) as ex:
        fut = [ex.submit(rodar, c, fase, i, vazio) for i in range(reps) for c in casos]
        res = [f.result() for f in fut]
    arq.with_name(f"resultado-{fase}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), "utf-8")
    print("caso | acerto média (mín-máx) | tokens entrada | tokens saída | seg | US$ equiv. | erros")
    for c in casos:
        g = [r for r in res if r["caso"] == c["id"]]
        m = lambda k: st.mean([r.get(k) or 0 for r in g])
        ac = [r["acerto"] for r in g]
        print(f"{c['id']} | {m('acerto'):.2f} ({min(ac):.2f}-{max(ac):.2f}) | {m('tok_entrada'):.0f} |"
              f" {m('tok_saida'):.0f} | {m('seg'):.0f} | {m('usd'):.3f} | {[r['erro'] for r in g if r.get('erro')]}")
    print(f"total US$ equiv.: {sum(r.get('usd') or 0 for r in res):.2f}")


if __name__ == "__main__":
    main()
