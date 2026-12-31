"""Clona (raso e esparso) as fontes git de SOURCES.yaml no commit registrado. SOURCES.yaml é YAML em sintaxe JSON.

  python scripts/fontes.py        fonte sem commit registrado recebe o atual
"""
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARQ = RAIZ / "knowledge" / "SOURCES.yaml"


def git(d, *a, **k):
    return subprocess.run(["git", "-C", str(d), *a], check=True, capture_output=True, text=True, timeout=400, **k).stdout.strip()


def clonar(f):
    d = RAIZ / f["dir"]
    try:
        if not (d / ".git").exists():
            d.mkdir(parents=True, exist_ok=True)
            git(d, "init", "-q")
            git(d, "config", "core.longpaths", "true")
            git(d, "remote", "add", "origin", f"https://github.com/{f['repo']}")
            git(d, "sparse-checkout", "set", "--no-cone", "--stdin",
                input="\n".join(["/LICENSE*", "/NOTICE*", "/COPYING*", *f["caminhos"]]) + "\n")
            git(d, "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", f["commit"] or "HEAD")
            git(d, "checkout", "-q", "--detach", "FETCH_HEAD")
        f["commit"] = git(d, "rev-parse", "HEAD")
        arqs = [a for a in d.rglob("*") if a.is_file() and ".git" not in a.parts]
        lic = next((a for a in arqs if a.parent == d and a.name.upper().startswith(("LICENSE", "COPYING"))), None)
        titulo = " ".join(lic.read_text("utf-8", "replace").split())[:70] if lic else "SEM ARQUIVO"
        return f"{f['repo']} | {len(arqs)} arq | {sum(a.stat().st_size for a in arqs) / 1e6:.1f} MB | {titulo}"
    except subprocess.SubprocessError as e:
        return f"{f['repo']} | ERRO {getattr(e, 'stderr', '') or e}"[:250]


if __name__ == "__main__":
    fontes = json.loads(ARQ.read_text("utf-8"))
    with ThreadPoolExecutor(12) as ex:
        print("\n".join(ex.map(clonar, [f for f in fontes if f.get("repo", "").count("/") == 1])))
    ARQ.write_text(json.dumps(fontes, indent=1, ensure_ascii=False) + "\n", "utf-8", newline="\n")
