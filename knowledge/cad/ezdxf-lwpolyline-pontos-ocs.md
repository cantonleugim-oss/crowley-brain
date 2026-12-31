---
fonte: https://github.com/mozman/ezdxf
commit: 74f590eb5fe091d38dbf1a41dff041a3147770e2
licenca: MIT
---

# LWPolyline: formato dos pontos e OCS

Os pontos (x, y) de uma LWPOLYLINE ficam em OCS, e o z em `dxf.elevation`. Para coordenadas WCS, use `vertices_in_wcs()`.

O formato padrão é `xyseb`. Uma tupla `(x, y, v)` não define bulge: o terceiro valor é a largura inicial. Para passar bulge, use `format="xyb"` ou a tupla completa.

`line[0]` sempre retorna 5 valores. O context manager `points()` não é mais necessário para ter desempenho, mas permite um formato próprio.

Larguras por segmento só funcionam sem `dxf.const_width`; remova-o com `line.dxf.discard("const_width")`.

Bulge > 0 põe a curva à direita da linha, e bulge < 0 à esquerda. Valor 1 é um semicírculo.

## Fontes

- `docs/source/tutorials/lwpolyline.rst#L16`: "located in the :ref:`OCS` and the z-axis is stored in the"
- `docs/source/tutorials/lwpolyline.rst#L18`: "The method :class:`~ezdxf.entities.LWPolyline.vertices_in_wcs` returns the"
- `docs/source/tutorials/lwpolyline.rst#L49`: "The index operator ``[]`` always returns polyline points as 5-tuple"
- `docs/source/tutorials/lwpolyline.rst#L62`: "manager is not required anymore, but the context manager still exist and has the"
- `docs/source/tutorials/lwpolyline.rst#L94`: "# set start_width, end_width to 0 to be ignored (x, y, 0, 0, bulge)."
- `docs/source/tutorials/lwpolyline.rst#L151`: "msp.add_lwpolyline([(0, 0, 0), (10, 0, 1), (20, 0, 0)], format="xyb")"
- `docs/source/tutorials/lwpolyline.rst#L105`: "Start- and end width only works if the DXF attribute :attr:`dxf.const_width` is"
- `docs/source/tutorials/lwpolyline.rst#L135`: "The curve is on the right side of the line for a bulge value > 0, and on the"
