"""Fumaça da skill gerar-prompt: 3 missões em clones limpos, com correção por estrutura."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FERR = "Skill,Read,Grep,Glob,WebSearch,WebFetch"
MISSOES = {
    "cad": "Quero um suporte de parede impresso em 3D para um monitor de 6 kg, com braço de 200 mm, que não quebre.",
    "saas": "Cria um SaaS de agendamento para barbearias com lembrete por WhatsApp, em plano gratuito.",
    "bug": "O login do meu sistema às vezes desloga o usuário sozinho. Arruma isso.",
}
EXIGE = {
    "bloco": r"(?ms)^`{3,}", "abre com /crowley": r"(?m)^\s*/crowley", "aceite": r"(?im)^#+ .*aceite",
    "premissas": r"(?im)^#+ .*premissas", "etapas": r"(?im)^#+ .*etapas", "conferir": r"\[CONFERIR",
    "parar": r"(?im)^#+ .*parar", "antes de colar": r"(?i)antes de colar",
}


def rodar(item):
    nome, missao = item
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        subprocess.run(["git", "clone", "-q", str(RAIZ), t], check=True)
        p = subprocess.run(
            [shutil.which("claude"), "-p", "--model", "sonnet", "--output-format", "json", "--no-session-persistence",
             "--setting-sources", "project", "--strict-mcp-config", "--max-budget-usd", "2", "--tools", FERR,
             "--allowedTools", FERR],
            input=missao + " Não me faça perguntas; assuma o que faltar.", capture_output=True, text=True,
            encoding="utf-8", cwd=t, timeout=400)
    d = json.loads(p.stdout)
    if isinstance(d, list):
        d = [x for x in d if x.get("type") == "result"][-1]
    texto = d.get("result") or ""
    saida = RAIZ / ".cache" / f"prompt-{nome}.md"
    saida.parent.mkdir(exist_ok=True)
    saida.write_text(texto, "utf-8")
    faltam = [k for k, r in EXIGE.items() if not re.search(r, texto)]
    return nome, faltam, d["num_turns"], round(d["duration_ms"] / 1000), round(d["total_cost_usd"], 2)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    with ThreadPoolExecutor(3) as ex:
        res = list(ex.map(rodar, MISSOES.items()))
    for nome, faltam, turnos, seg, usd in res:
        print(f"{nome}: {'ok' if not faltam else 'FALTA ' + ', '.join(faltam)} | turnos {turnos} | {seg}s | US$ {usd}")
    sys.exit(any(r[1] for r in res))
