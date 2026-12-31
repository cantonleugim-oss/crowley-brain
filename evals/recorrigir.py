"""Reaplica o corretor às respostas gravadas, para as duas fases usarem a mesma régua."""
import json
from pathlib import Path

from rodar import igual

for arq in Path(__file__).parent.glob("*/resultado-*.json"):
    casos = {c["id"]: c for c in json.loads((arq.parent / "casos.json").read_text("utf-8"))}
    res = json.loads(arq.read_text("utf-8"))
    for r in res:
        if "resposta" in r:
            g = casos[r["caso"]]["gabarito"]
            novo = {k: igual(v, r["resposta"].get(k)) for k, v in g.items()}
            if novo != r["campos"]:
                print(arq.parent.name, r["caso"], r["rep"], "acerto", r["acerto"], "->", sum(novo.values()) / len(novo))
            r["campos"], r["acerto"] = novo, sum(novo.values()) / len(novo)
    arq.write_text(json.dumps(res, indent=1, ensure_ascii=False), "utf-8", newline="\n")
