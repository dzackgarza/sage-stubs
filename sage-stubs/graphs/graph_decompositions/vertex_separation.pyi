from sage.structure.element import Element

def lower_bound(G: Element | int | str | bool | None) -> Element: ...
def linear_ordering_to_path_decomposition(
    G: Element | int | str | bool | None,
    L: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def vertex_separation_exp(
    G: Element | int | str | bool | None, verbose: bool
) -> Element: ...
def is_valid_ordering(
    G: Element | int | str | bool | None, L: Element | int | str | bool | None
) -> bool: ...
def width_of_path_decomposition(
    G: Element | int | str | bool | None, L: Element | int | str | bool | None
) -> Element: ...
