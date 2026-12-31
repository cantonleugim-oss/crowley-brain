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
FONTES = RAIZ / "knowledge" / "SOURCES.yaml"  # YAML em sintaxe JSON
TIPOS = {".rst", ".md", ".mdx", ".py", ".ipynb", ".cds", ".js", ".ts"}
DOMINIOS = ["claude-code", "dev-ia", "cad-fea", "saas", "calculo", "sap", "fiscal-br", "aeroespacial",
            "robotica-eletrica-mecanica", "ciencias"]
MAX_LINHAS, MAX_BLOCO, MAX_CHARS, MAX_ABRIR = 45, 1500, 2000, 7000


def blocos(texto):
    """Quebra em trechos por título (md/rst) ou por tamanho; devolve (linha, trecho)."""
    linhas = texto.splitlines()
    ini, atual, tam = 1, [], 0
    for n, linha in enumerate(linhas, 1):
        prox = linhas[n] if n < len(linhas) else ""
        titulo = re.match(r"#{1,4} ", linha) or (
            linha.strip() and re.fullmatch(r"([=\-*~^])\1{2,}", prox.strip())
        )
        if atual and (len(atual) >= MAX_LINHAS or tam >= MAX_BLOCO or (titulo and (len(atual) > 8 or tam > 400))):
            yield ini, "\n".join(atual)
            ini, atual, tam = n, [], 0
        atual.append(linha)
        tam += len(linha)
    if any(x.strip() for x in atual):
        yield ini, "\n".join(atual)


def ler(arq):
    """Texto do arquivo; de notebook, só as células, sem saídas nem imagens."""
    texto = arq.read_text("utf-8", errors="replace")
    if arq.suffix != ".ipynb":
        return texto
    try:
        return "\n\n".join("".join(c.get("source", "")) for c in json.loads(texto).get("cells", []))
    except json.JSONDecodeError:
        return ""


def indexar():
    t = time.time()
    DB.parent.mkdir(exist_ok=True)
    novo = DB.with_suffix(".novo")
    novo.unlink(missing_ok=True)
    con = sqlite3.connect(novo)
    con.execute(
        "create virtual table t using fts5(titulo, corpo, dominio, fonte unindexed, licenca unindexed,"
        " camada unindexed, tokenize=\"unicode61 remove_diacritics 2 tokenchars '_'\")"
    )
    total = 0
    fontes = json.loads(FONTES.read_text("utf-8"))
    itens = [(f["dir"], f["repo"], f["commit"], f["licenca"], f["dominio"], 1) for f in fontes]
    itens += [(d.relative_to(RAIZ).as_posix(), "nota", "", "ver nota", d.name, 2)
              for d in sorted((RAIZ / "knowledge").iterdir()) if d.is_dir() and not d.name.startswith("_")]
    for pasta, repo, commit, lic, dominio, camada in itens:
        base = RAIZ / pasta
        for arq in sorted(base.rglob("*")):
            rel = arq.relative_to(base).as_posix()
            if arq.suffix not in TIPOS or arq.name in {"AGENTS.md", "CLAUDE.md"} or ".git" in arq.parts or arq.is_symlink() or not arq.is_file():
                continue
            for linha, corpo in blocos(ler(arq)):
                fonte = f"{repo}@{commit[:14]}:{rel}#L{linha}" if commit else f"{pasta}/{rel}#L{linha}"
                con.execute("insert into t values (?,?,?,?,?,?)", (f"{repo} {rel}", corpo, dominio, fonte, lic, camada))
                total += 1
    con.commit()
    con.close()
    novo.replace(DB)
    print(f"{total} trechos em {time.time() - t:.1f}s")


def buscar(consulta, n=3, dominio=None):
    termos = [x for x in re.findall(r"\w+", consulta) if len(x) > 2 or x.isdigit()]
    if not termos:
        return []
    con = sqlite3.connect(f"{DB.as_uri()}?mode=ro", uri=True)
    q = "{titulo corpo} : (" + " OR ".join(f'"{x}"' for x in termos) + ")"
    if dominio in DOMINIOS:
        q += f' AND dominio : "{dominio}"'
    linhas = con.execute(
        "select fonte, licenca, corpo from t where t match ? order by bm25(t, 3.0, 1.0, 0.0) limit ?",
        (q, max(1, min(int(n), 10))),
    ).fetchall()
    con.close()
    return [{"fonte": f, "licenca": l, "trecho": c[:MAX_CHARS]} for f, l, c in linhas]


def abrir(fonte, linhas=80):
    """Lê o arquivo de uma `fonte` devolvida pela busca, a partir da linha dela."""
    m = re.fullmatch(r"(?:(?P<repo>[^@]+)@[^:]+(?::[0-9a-f]+)?:)?(?P<rel>.+?)(?:#L(?P<n>\d+))?", fonte.strip())
    fontes = {f["repo"]: f["dir"] for f in json.loads(FONTES.read_text("utf-8"))}
    if m and (re.search(r"[\\:]|^/|(^|/)\.\.(/|$)", m["rel"]) or "//" in m["rel"]):  # antes de tocar o disco: absoluto, UNC, ..
        raise ValueError("caminho recusado")
    if not m or (m["repo"] and m["repo"] not in fontes):
        raise ValueError("fonte desconhecida; use o campo `fonte` devolvido por `buscar`")
    base = (RAIZ / (fontes[m["repo"]] if m["repo"] else "knowledge")).resolve()
    arq = (base / m["rel"] if m["repo"] else RAIZ / m["rel"]).resolve()
    if not arq.is_relative_to(base) or not arq.is_file():
        raise ValueError("arquivo fora da base")
    ini = max(1, int(m["n"] or 1))
    trecho = "\n".join(ler(arq).splitlines()[ini - 1:ini - 1 + max(1, min(int(linhas), 300))])
    return trecho[:MAX_ABRIR] + ("\n[cortado]" if len(trecho) > MAX_ABRIR else "")


FERRAMENTAS = [{
    "name": "buscar",
    "description": "Busca na base local curada (documentação técnica com fonte e commit). Use antes de navegar na web. "
    "Consulta curta, com nomes de API e termos em inglês; em fiscal-br, em português, com o artigo se souber. Informe o "
    "domínio. Achou o arquivo certo mas falta um detalhe: use `abrir`, não repita a busca.",
    "inputSchema": {
        "type": "object",
        "properties": {"consulta": {"type": "string"}, "n": {"type": "integer", "default": 3},
                       "dominio": {"type": "string", "enum": DOMINIOS}},
        "required": ["consulta"],
    },
}, {
    "name": "abrir",
    "description": "Abre o arquivo de uma `fonte` devolvida por `buscar`, a partir da linha indicada. Mude o número depois "
    "de #L para ler outra parte.",
    "inputSchema": {
        "type": "object",
        "properties": {"fonte": {"type": "string"}, "linhas": {"type": "integer", "default": 80}},
        "required": ["fonte"],
    },
}]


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
            resp["result"] = {"tools": FERRAMENTAS}
        elif metodo == "tools/call":
            a = p.get("arguments") or {}
            try:
                if p.get("name") == "abrir":
                    txt = abrir(a["fonte"], a.get("linhas", 80))
                else:
                    achados = buscar(a["consulta"], a.get("n", 3), a.get("dominio"))
                    txt = "\n\n".join(f"### {x['fonte']} ({x['licenca']})\n{x['trecho']}" for x in achados) or "nada encontrado"
                erro = False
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
        for r in buscar(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 3):
            print(f"## {r['fonte']} ({r['licenca']})\n{r['trecho']}\n")
    elif cmd == "mcp":
        mcp()
    else:
        sys.exit(__doc__)
