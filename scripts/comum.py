"""Chamada de `claude -p` só com leitura e conferência de citações literais."""
import json
import re
import shutil
import subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONTES = json.loads((RAIZ / "knowledge/SOURCES.yaml").read_text("utf-8"))


def do_dominio(d):
    return [f for f in FONTES if f["dominio"] == d]


def modelo(prompt, esquema, cwd=RAIZ / ".cache/src", nome="sonnet", teto="3", limite=560):
    p = subprocess.run(
        [shutil.which("claude"), "-p", "--model", nome, "--output-format", "json", "--no-session-persistence",
         "--max-budget-usd", teto, "--strict-mcp-config", "--setting-sources", "local", "--disable-slash-commands",
         "--tools", "Read,Grep,Glob", "--json-schema", json.dumps(esquema)],
        input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=limite)
    d = json.loads(p.stdout)
    if isinstance(d, list):
        d = [x for x in d if x.get("type") == "result"][-1]
    if not d.get("structured_output"):
        raise RuntimeError(str(d.get("result") or d.get("subtype"))[:300])
    return d["structured_output"], d.get("total_cost_usd") or 0


def limpa(s):
    return re.sub(r"\s+", " ", s).strip()


def relativo(caminho):
    """Recusa absoluto, UNC, unidade e `..` sem tocar o disco."""
    return not re.search(r"[\\:]|^/|//|(^|/)\.\.(/|$)", caminho)


def confere(base, c):
    """Linha real do trecho citado, ou None. Em notebook, aceita o trecho em qualquer linha."""
    if not relativo(c["arquivo"]):
        return None
    arq = (base / c["arquivo"]).resolve()
    if not arq.is_relative_to(base.resolve()) or not arq.is_file():
        return None
    alvo = limpa(c["trecho"])
    linhas = arq.read_text("utf-8", errors="replace").splitlines()
    ok = [i + 1 for i, x in enumerate(linhas) if len(alvo) >= 6 and (alvo in limpa(x) or alvo in limpa(x.replace('\\"', '"')))]
    return min(ok, key=lambda n: abs(n - c["linha"])) if ok else None


CITACAO = {"type": "object", "required": ["arquivo", "linha", "trecho"], "properties": {
    "arquivo": {"type": "string"}, "linha": {"type": "integer"}, "trecho": {"type": "string"}}}
