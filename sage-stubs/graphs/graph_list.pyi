from sage.structure.element import Element

def from_whatever(
    data: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def from_graph6(
    data: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def from_sparse6(
    data: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def to_graph6(
    graphs: Element | int | str | bool | None,
    file: Element | int | str | bool | None,
    output_list: Element | int | str | bool | None,
) -> Element: ...
def to_sparse6(
    graphs: Element | int | str | bool | None,
    file: Element | int | str | bool | None,
    output_list: Element | int | str | bool | None,
) -> Element: ...
def to_graphics_array(graph_list: Element | int | str | bool | None) -> Element: ...
def show_graphs(graph_list: Element | int | str | bool | None) -> Element: ...
