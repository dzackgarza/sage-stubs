from sage.structure.element import Element

def index_face_set(
    face_list: Element | int | str | bool | None,
    point_list: Element | int | str | bool | None,
    enclosed: Element | int | str | bool | None,
) -> Element: ...
def prep(
    G: Element | int | str | bool | None,
    center: Element | int | str | bool | None,
    size: Element | int | str | bool | None,
    kwds: Element | int | str | bool | None,
) -> Element: ...
def tetrahedron(
    center: Element | int | str | bool | None, size: Element | int | str | bool | None
) -> Element: ...
def cube(
    center: Element | int | str | bool | None,
    size: Element | int | str | bool | None,
    color: Element | int | str | bool | None,
    frame_thickness: Element | int | str | bool | None,
    frame_color: Element | int | str | bool | None,
) -> Element: ...
def octahedron(
    center: Element | int | str | bool | None, size: Element | int | str | bool | None
) -> Element: ...
def dodecahedron(
    center: Element | int | str | bool | None, size: Element | int | str | bool | None
) -> Element: ...
def icosahedron(
    center: Element | int | str | bool | None, size: Element | int | str | bool | None
) -> Element: ...
