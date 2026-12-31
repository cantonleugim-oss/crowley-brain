"""Índice FTS5 do crowley-brain, sem modelo e sem rede.

  python buscar.py indexar                 reconstrói .cache/brain.db
  python buscar.py buscar "consulta" [n]   trechos curtos com fonte
  python buscar.py mcp                     servidor MCP (stdio) com a ferramenta `buscar`
"""
import json
import re
import sqlite3
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DB = RAIZ / ".cache" / "brain.db"
FONTES = json.loads((RAIZ / "knowledge" / "fontes-indice.json").read_text("utf-8"))
MAX_LINHAS, MAX_CHARS = 45, 1400


def blocos(texto):
    """Quebra em trechos por título (md/rst) ou por tamanho; devolve (linha, trecho)."""
    linhas = texto.splitlines()
    ini, atual = 1, []
    for n, linha in enumerate(linhas, 1):
        prox = linhas[n] if n < len(linhas) else ""
        titulo = re.match(r"#{1,4} ", linha) or (
            linha.strip() and re.fullmatch(r"([=\-*~^])\1{2,}", prox.strip())
        )
        if atual and (len(atual) >= MAX_LINHAS or (titulo and len(atual) > 8)):
            yield ini, "\n".join(atual)
            ini, atual = n, []
        atual.append(linha)
    if any(x.strip() for x in atual):
        yield ini, "\n".join(atual)


def indexar():
    t = time.time()
    DB.parent.mkdir(exist_ok=True)
    novo = DB.with_suffix(".novo")
    novo.unlink(missing_ok=True)
    con = sqlite3.connect(novo)
    con.execute(
        "create virtual table t using fts5(titulo, corpo, fonte unindexed, licenca unindexed,"
        " camada unindexed, tokenize=\"unicode61 remove_diacritics 2 tokenchars '_'\")"
    )
    total = 0
    itens = [(f["dir"], f["repo"], f["commit"], f["licenca"], 1) for f in FONTES]
    itens.append(("knowledge", "crowley-brain", "", "ver nota", 2))
    for pasta, repo, commit, lic, camada in itens:
        base = RAIZ / pasta
        for arq in sorted(base.rglob("*")):
            rel = arq.relative_to(base).as_posix()
            if arq.suffix not in {".rst", ".md", ".py"} or ".git" in arq.parts or "_pendentes" in rel:
                continue
            texto = arq.read_text("utf-8", errors="replace")
            for linha, corpo in blocos(texto):
                fonte = f"{repo}@{commit[:12]}:{rel}#L{linha}" if commit else f"{rel}#L{linha}"
                con.execute("insert into t values (?,?,?,?,?)", (rel, corpo, fonte, lic, camada))
                total += 1
    con.commit()
    con.close()
    novo.replace(DB)
    print(f"{total} trechos em {time.time() - t:.1f}s")


def buscar(consulta, n=5):
    termos = [x for x in re.findall(r"\w+", consulta) if len(x) > 2]
    if not termos:
        return []
    con = sqlite3.connect(f"{DB.as_uri()}?mode=ro", uri=True)
    q = " OR ".join(f'"{x}"' for x in termos)
    linhas = con.execute(
        "select fonte, licenca, corpo from t where t match ? order by bm25(t, 3.0, 1.0) limit ?",
        (q, max(1, min(int(n), 10))),
    ).fetchall()
    con.close()
    return [{"fonte": f, "licenca": l, "trecho": c[:MAX_CHARS]} for f, l, c in linhas]


FERRAMENTA = {
    "name": "buscar",
    "description": "Busca na base local curada (documentação técnica com fonte e commit). "
    "Use antes de navegar na web. Consulte com termos em inglês e nomes de API.",
    "inputSchema": {
        "type": "object",
        "properties": {"consulta": {"type": "string"}, "n": {"type": "integer", "default": 5}},
        "required": ["consulta"],
    },
}


def mcp():
    for bruto in sys.stdin.buffer:
        if not bruto.strip():
            continue
        m = json.loads(bruto)
        if "id" not in m:
            continue
        metodo, p = m.get("method"), m.get("params") or {}
        resp = {"jsonrpc": "2.0", "id": m["id"]}
        if metodo == "initialize":
            resp["result"] = {
                "protocolVersion": p.get("protocolVersion", "2025-06-18"),
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "brain", "version": "0.1.0"},
            }
        elif metodo == "tools/list":
            resp["result"] = {"tools": [FERRAMENTA]}
        elif metodo == "tools/call":
            a = p.get("arguments") or {}
            try:
                txt, erro = json.dumps(buscar(a["consulta"], a.get("n", 5)), ensure_ascii=False), False
            except Exception as e:
                txt, erro = f"erro: {e}", True
            resp["result"] = {"content": [{"type": "text", "text": txt}], "isError": erro}
        elif metodo == "ping":
            resp["result"] = {}
        else:
            resp["error"] = {"code": -32601, "message": "método desconhecido"}
        sys.stdout.buffer.write(json.dumps(resp).encode() + b"\n")
        sys.stdout.buffer.flush()


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "indexar":
        indexar()
    elif cmd == "buscar":
        sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        for r in buscar(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 5):
            print(f"## {r['fonte']} ({r['licenca']})\n{r['trecho']}\n")
    elif cmd == "mcp":
        mcp()
    else:
        sys.exit(__doc__)
