"""Compara as fontes com o commit ou hash registrado, sem modelo. Imprime relatório em Markdown; vazio se nada mudou."""
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FONTES = json.loads((RAIZ / "knowledge/SOURCES.yaml").read_text("utf-8"))


def api(caminho):
    cab = {"User-Agent": "crowley-brain", "Accept": "application/vnd.github+json"}
    if os.environ.get("GH_TOKEN"):
        cab["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request("https://api.github.com/" + caminho, headers=cab), timeout=60) as r:
        return json.load(r)


def regex(padroes):
    """Padrões do sparse-checkout em expressão regular."""
    partes = []
    for p in padroes:
        p = re.escape(p.lstrip("/")).replace(r"\*\*/", "(?:.*/)?").replace(r"\*", "[^/]*")
        partes.append(p + (".*" if p.endswith("/") else "$"))
    return re.compile("|".join(partes))


def ver(f):
    try:
        if f.get("url"):
            from fontes_web import texto
            corpo = subprocess.run(["curl", "-fsSL", "-m", "80", "-A", "crowley-brain/0.1", f["url"]], check=True, capture_output=True).stdout
            novo = "sha256:" + hashlib.sha256(texto(corpo, corpo[:4] == b"%PDF").encode()).hexdigest()
            return None if novo == f["commit"] else f"- **{f['dominio']}** [{f['repo']}]({f['url']}): texto mudou desde {f['consultado']}"
        d = api(f"repos/{f['repo']}/compare/{f['commit']}...HEAD")
        pad = regex(f["caminhos"])
        arqs = [a["filename"] for a in d.get("files", []) if pad.match(a["filename"])]
        cheio = len(d.get("files", [])) >= 300
        if not arqs and not cheio:
            return None
        n = f"{len(arqs)} arquivo(s) monitorado(s)" + (" ou mais (comparação cortada em 300 pelo GitHub)" if cheio else "")
        return f"- **{f['dominio']}** [{f['repo']}]({d['html_url']}): {n}" + "".join(f"\n  - `{a}`" for a in arqs if re.fullmatch(r"[\w./+-]{1,150}", a))[:900]
    except Exception as e:
        return f"- **{f['dominio']}** {f['repo']}: não foi possível conferir ({type(e).__name__})"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    with ThreadPoolExecutor(8) as ex:
        linhas = [x for x in ex.map(ver, FONTES) if x]
    if linhas:
        print(f"{len(linhas)} de {len(FONTES)} fontes mudaram ou falharam. Nada foi alterado na base.\n")
        print("\n".join(linhas))
        print("\nPara atualizar no Predator: `/crowley MODO: execução Atualize a base crowley-brain com as fontes deste aviso.`")
