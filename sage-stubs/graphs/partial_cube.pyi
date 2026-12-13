from sage.structure.element import Element

def breadth_first_level_search(
    G: Element | int | str | bool | None, start: Element | int | str | bool | None
) -> Element: ...
def depth_first_traversal(
    G: Element | int | str | bool | None, start: Element | int | str | bool | None
) -> Element: ...
def is_partial_cube(
    G: Element | int | str | bool | None, certificate: Element | int | str | bool | None
) -> bool: ...
