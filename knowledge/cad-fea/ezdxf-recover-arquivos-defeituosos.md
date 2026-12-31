---
fontes:
  - https://github.com/mozman/ezdxf | 74f590eb5fe091d38db | MIT | 2026-12-31
---

# ezdxf.recover: auditoria, perdas e arquivos não confiáveis

`recover.readfile` repara o que puder e roda o audit, retornando `(doc, auditor)`. Verifique `auditor.has_errors`. Erros de decodificação (provavelmente dados binários em XRECORD) não lançam `DXFStructureError`; regravar esses arquivos pode gerar DXF inválido ou perder informação. Para recusá-los, use `errors='strict'`, que lança `UnicodeDecodeError`. Reparar não é isolar: um DXF de origem não confiável pode consumir CPU e memória em excesso.

Termos: recover.readfile, corrupted DXF, audit, untrusted file, arquivo corrompido, recuperação

## Fontes

- mozman/ezdxf `docs/source/drawing/recover.rst#L23`: "doc, auditor = recover.readfile("messy.dxf")"
- mozman/ezdxf `docs/source/drawing/recover.rst#L46`: ":class:`DXFStructureError` exception will be raised, because for many use"
- mozman/ezdxf `docs/source/drawing/recover.rst#L49`: "Writing such files back with `ezdxf` may create **invalid** DXF files, or"
- mozman/ezdxf `docs/source/drawing/recover.rst#L52`: "To avoid this problem use :code:`recover.readfile(filename, errors='strict')`"
- mozman/ezdxf `docs/source/drawing/recover.rst#L59`: "but do not sandbox them. Loading a DXF file from an untrusted source can"
