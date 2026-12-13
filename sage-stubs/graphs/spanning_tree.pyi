from sage.structure.element import Element

def kruskal(
    G: Element | int | str | bool | None,
    by_weight: Element | int | str | bool | None,
    weight_function: Element | int | str | bool | None,
    check_weight: Element | int | str | bool | None,
    check: bool,
) -> Element: ...
def kruskal_iterator(
    G: Element | int | str | bool | None,
    by_weight: Element | int | str | bool | None,
    weight_function: Element | int | str | bool | None,
    check_weight: Element | int | str | bool | None,
    check: bool,
) -> Element: ...
def boruvka(
    G: Element | int | str | bool | None,
    by_weight: Element | int | str | bool | None,
    weight_function: Element | int | str | bool | None,
    check_weight: Element | int | str | bool | None,
    check: bool,
) -> Element: ...
def random_spanning_tree(
    G: Element | int | str | bool | None,
    output_as_graph: Element | int | str | bool | None,
    by_weight: Element | int | str | bool | None,
    weight_function: Element | int | str | bool | None,
    check_weight: Element | int | str | bool | None,
) -> Element: ...
def spanning_trees(
    g: Element, labels: Element | int | str | bool | None
) -> Element: ...
def edge_disjoint_spanning_trees(
    G: Element | int | str | bool | None,
    k: int,
    by_weight: Element | int | str | bool | None,
    weight_function: Element | int | str | bool | None,
    check_weight: Element | int | str | bool | None,
) -> Element: ...
