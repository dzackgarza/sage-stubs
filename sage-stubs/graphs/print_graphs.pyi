from sage.structure.element import Element

def print_header_ps(s: int) -> Element: ...
def print_header_eps(
    s: int,
    xmin: Element | int | str | bool | None,
    ymin: Element | int | str | bool | None,
    xmax: Element | int | str | bool | None,
    ymax: Element | int | str | bool | None,
) -> Element: ...
def print_functions(s: int) -> Element: ...
def print_graph_ps(
    vert_ls: Element | int | str | bool | None,
    edge_iter: Element | int | str | bool | None,
    pos_dict: Element | int | str | bool | None,
) -> Element: ...
def print_graph_eps(
    vert_ls: Element | int | str | bool | None,
    edge_iter: Element | int | str | bool | None,
    pos_dict: Element | int | str | bool | None,
) -> Element: ...
