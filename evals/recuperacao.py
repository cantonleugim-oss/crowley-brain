"""Recuperação sem modelo: a fonte certa está entre os 5 primeiros trechos? Limite 80% por domínio."""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
from buscar import buscar  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
DIRS = {f["dir"].split("/")[-1]: f["repo"] for f in json.loads((RAIZ / "knowledge/SOURCES.yaml").read_text("utf-8"))}
ruim = 0
for arq in sorted((RAIZ / "evals").glob("*/recuperacao.json")):
    d, perg = arq.parent.name, json.loads(arq.read_text("utf-8"))
    falhas = []
    for p in perg:
        certos = {f"{DIRS[a.split('/')[0]]}|{a.split('/', 1)[1]}" for a in p["arquivos"] if a.split("/")[0] in DIRS}
        achados = [r["fonte"] for r in buscar(p["consulta"], 5, d)]
        vistos = {f"{x.split('@')[0]}|{x.split(':')[-1].split('#L')[0]}" for x in achados}
        if not certos & vistos:
            falhas.append(p["consulta"])
    taxa = 1 - len(falhas) / len(perg)
    ruim += taxa < 0.8
    print(f"{d}: {taxa:.0%}" + (f" | falhou: {falhas}" if "-v" in sys.argv and falhas else ""))
sys.exit(ruim > 0)
