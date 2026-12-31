"""Baixa fontes oficiais web de SOURCES.yaml, converte em texto e registra hash e data. Falha não apaga a cópia anterior.
PDF exige pypdf (ambiente .venv)."""
import hashlib
import html
import io
import json
import os
import re
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARQ = RAIZ / "knowledge" / "SOURCES.yaml"


def texto(corpo, pdf):
    if pdf:
        from pypdf import PdfReader
        paginas = [p.extract_text() or "" for p in PdfReader(io.BytesIO(corpo)).pages]
        return "\n".join(f"## Página {i}\n{t}" for i, t in enumerate(paginas, 1))
    t = corpo.decode("utf-8", "replace")
    t = re.sub(r"(?is)<(script|style|head|nav|footer).*?</\1>", " ", t)
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"(?i)<(br|/p|/div|/tr|/li|/h\d)[^>]*>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    linhas = (re.sub(r"\s+", " ", x).strip() for x in t.splitlines())
    t = "\n".join(x for x in linhas if x)
    return re.sub(r"(?m)^(Art\. ?\d+[^\s]*)", r"\n## \1\n\1", t)


def baixar(f):
    try:
        # curl do sistema: no Windows usa o repositório de certificados do sistema, que completa cadeias incompletas
        curl = r"C:\Windows\System32\curl.exe" if os.name == "nt" else "curl"
        corpo = subprocess.run([curl, "-fsSL", "-m", "80", "-A", "crowley-brain/0.1", f["url"]],
                               check=True, capture_output=True).stdout
        t = texto(corpo, corpo[:4] == b"%PDF")
        d = RAIZ / f["dir"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "texto.md").write_text(t, "utf-8", newline="\n")
        f["commit"] = "sha256:" + hashlib.sha256(t.encode()).hexdigest()
        f["consultado"] = time.strftime("%Y-%m-%d")
        return f"{f['repo']} | {len(t) / 1e3:.0f} mil caracteres | {len(re.findall('(?m)^## ', t))} seções"
    except Exception as e:
        return f"{f['repo']} | ERRO {type(e).__name__}: {e}"[:200]


if __name__ == "__main__":
    fontes = json.loads(ARQ.read_text("utf-8"))
    with ThreadPoolExecutor(6) as ex:
        print("\n".join(ex.map(baixar, [f for f in fontes if f.get("url")])))
    ARQ.write_text(json.dumps(fontes, indent=1, ensure_ascii=False) + "\n", "utf-8", newline="\n")
