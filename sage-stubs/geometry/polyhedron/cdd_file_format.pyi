from sage.structure.element import Element

def cdd_Vrepresentation(
    cdd_type: Element | int | str | bool | None,
    vertices: Element | int | str | bool | None,
    rays: Element | int | str | bool | None,
    lines: Element | int | str | bool | None,
    file_output: Element | int | str | bool | None,
) -> Element: ...
def cdd_Hrepresentation(
    cdd_type: Element | int | str | bool | None,
    ieqs: Element | int | str | bool | None,
    eqns: Element | int | str | bool | None,
    file_output: Element | int | str | bool | None,
) -> Element: ...
