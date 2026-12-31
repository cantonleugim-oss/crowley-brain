---
fonte: https://github.com/mozman/ezdxf
commit: 74f590eb5fe091d38dbf1a41dff041a3147770e2
licenca: MIT
---

# Carregamento, recover e auditoria

Caminho rápido: `ezdxf.readfile()`. Se levantar `ezdxf.DXFError`, tente `recover.readfile()`, que retorna a tupla `(doc, auditor)`, não só o documento. Ele repara e audita automaticamente, mas é mais lento.

Depois de `ezdxf.readfile()`, a auditoria é explícita: `auditor = doc.audit()`. Verifique `auditor.has_errors`.

Armadilha: `recover` pode carregar arquivos com erros de decodificação sem levantar `DXFStructureError`; regravá-los pode gerar DXF inválido ou perder dados. Para falhar nesses casos, use `errors='strict'` e capture `UnicodeDecodeError`.

Reparar não é isolar: rode arquivos não confiáveis em processo separado, com limites de tempo e memória.

## Fontes

- `docs/source/drawing/recover.rst#L23`: "doc, auditor = recover.readfile("messy.dxf")"
- `docs/source/drawing/recover.rst#L13`: "flaws as possible and run the required audit process automatically"
- `docs/source/drawing/recover.rst#L39`: ":func:`ezdxf.read` or :func:`ezdxf.readfile` is faster."
- `docs/source/drawing/recover.rst#L119`: "except ezdxf.DXFError:"
- `docs/source/drawing/recover.rst#L98`: "auditor = doc.audit()"
- `docs/source/drawing/recover.rst#L49`: "Writing such files back with `ezdxf` may create **invalid** DXF files, or"
- `docs/source/drawing/recover.rst#L52`: "To avoid this problem use :code:`recover.readfile(filename, errors='strict')`"
- `docs/source/drawing/recover.rst#L59`: "but do not sandbox them. Loading a DXF file from an untrusted source can"
