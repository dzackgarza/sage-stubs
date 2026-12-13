from sage.structure.element import Element

def orient(
    G: Element | int | str | bool | None,
    f: Element,
    weighted: Element | int | str | bool | None,
    data_structure: Element | int | str | bool | None,
    sparse: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
    hash_labels: Element | int | str | bool | None,
) -> Element: ...
def orientations(
    G: Element | int | str | bool | None,
    data_structure: Element | int | str | bool | None,
    sparse: Element | int | str | bool | None,
) -> Element: ...
def acyclic_orientations(G: Element | int | str | bool | None) -> Element: ...
def strong_orientation(G: Element | int | str | bool | None) -> Element: ...
def strong_orientations_iterator(G: Element | int | str | bool | None) -> Element: ...
def random_orientation(G: Element | int | str | bool | None) -> Element: ...
def minimum_outdegree_orientation(
    G: Element | int | str | bool | None,
    use_edge_labels: Element | int | str | bool | None,
    solver: Element | int | str | bool | None,
    verbose: bool,
) -> Element: ...
def bounded_outdegree_orientation(
    G: Element | int | str | bool | None,
    bound: int,
    solver: Element | int | str | bool | None,
    verbose: bool,
) -> Element: ...
def eulerian_orientation(G: Element | int | str | bool | None) -> Element: ...
