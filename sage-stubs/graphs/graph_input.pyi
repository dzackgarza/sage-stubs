from sage.structure.element import Element

def from_graph6(
    G: Element | int | str | bool | None, g6_string: Element | int | str | bool | None
) -> Element: ...
def from_sparse6(
    G: Element | int | str | bool | None, g6_string: Element | int | str | bool | None
) -> Element: ...
def from_dig6(
    G: Element | int | str | bool | None, dig6_string: Element | int | str | bool | None
) -> Element: ...
def from_seidel_adjacency_matrix(
    G: Element | int | str | bool | None, M: Element | int | str | bool | None
) -> Element: ...
def from_adjacency_matrix(
    G: Element | int | str | bool | None,
    M: Element | int | str | bool | None,
    loops: Element | int | str | bool | None,
    multiedges: Element | int | str | bool | None,
    weighted: Element | int | str | bool | None,
) -> Element: ...
def from_incidence_matrix(
    G: Element | int | str | bool | None,
    M: Element | int | str | bool | None,
    loops: Element | int | str | bool | None,
    multiedges: Element | int | str | bool | None,
    weighted: Element | int | str | bool | None,
) -> Element: ...
def from_oriented_incidence_matrix(
    G: Element | int | str | bool | None,
    M: Element | int | str | bool | None,
    loops: Element | int | str | bool | None,
    multiedges: Element | int | str | bool | None,
    weighted: Element | int | str | bool | None,
) -> Element: ...
def from_dict_of_dicts(
    G: Element | int | str | bool | None,
    M: Element | int | str | bool | None,
    loops: Element | int | str | bool | None,
    multiedges: Element | int | str | bool | None,
    weighted: Element | int | str | bool | None,
    convert_empty_dict_labels_to_None: Element | int | str | bool | None,
) -> Element: ...
def from_dict_of_lists(
    G: Element | int | str | bool | None,
    D: Element | int | str | bool | None,
    loops: Element | int | str | bool | None,
    multiedges: Element | int | str | bool | None,
    weighted: Element | int | str | bool | None,
) -> Element: ...
def from_networkx_graph(
    G: Element | int | str | bool | None,
    gnx: Element | int | str | bool | None,
    weighted: Element | int | str | bool | None,
    loops: Element | int | str | bool | None,
    multiedges: Element | int | str | bool | None,
    convert_empty_dict_labels_to_None: Element | int | str | bool | None,
) -> Element: ...
