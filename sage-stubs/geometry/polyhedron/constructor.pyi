from sage.rings.ring import Ring
from sage.structure.element import Element

def Polyhedron(
    vertices: Element | int | str | bool | None,
    rays: Element | int | str | bool | None,
    lines: Element | int | str | bool | None,
    ieqs: Element | int | str | bool | None,
    eqns: Element | int | str | bool | None,
    ambient_dim: Element | int | str | bool | None,
    base_ring: Ring,
    minimize: Element | int | str | bool | None,
    verbose: bool,
    backend: Element | int | str | bool | None,
    mutable: Element | int | str | bool | None,
) -> Element: ...
