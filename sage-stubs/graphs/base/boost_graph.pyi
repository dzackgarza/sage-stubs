from sage.structure.element import Element

def edge_connectivity(g: Element) -> Element: ...
def clustering_coeff(
    g: Element, vertices: Element | int | str | bool | None
) -> Element: ...
def dominator_tree(
    g: Element,
    root: Element | int | str | bool | None,
    return_dict: Element | int | str | bool | None,
    reverse: Element | int | str | bool | None,
) -> Element: ...
def bandwidth_heuristics(g: Element, algorithm: str) -> Element: ...
def blocks_and_cut_vertices(
    g: Element, forbidden_vertices: Element | int | str | bool | None
) -> Element: ...
def shortest_paths(
    g: Element,
    start: Element | int | str | bool | None,
    weight_function: Element | int | str | bool | None,
    algorithm: str,
) -> Element: ...
def johnson_shortest_paths(
    g: Element,
    weight_function: Element | int | str | bool | None,
    distances: Element | int | str | bool | None,
    predecessors: Element | int | str | bool | None,
) -> Element: ...
def floyd_warshall_shortest_paths(
    g: Element,
    weight_function: Element | int | str | bool | None,
    distances: Element | int | str | bool | None,
    predecessors: Element | int | str | bool | None,
) -> Element: ...
def johnson_closeness_centrality(
    g: Element, weight_function: Element | int | str | bool | None
) -> Element: ...
def min_cycle_basis(
    g_sage: Element | int | str | bool | None,
    weight_function: Element | int | str | bool | None,
    by_weight: Element | int | str | bool | None,
) -> Element: ...
def eccentricity_DHV(
    g: Element,
    vertex_list: Element | int | str | bool | None,
    weight_function: Element | int | str | bool | None,
    check_weight: Element | int | str | bool | None,
) -> Element: ...
def radius_DHV(
    g: Element,
    weight_function: Element | int | str | bool | None,
    check_weight: Element | int | str | bool | None,
) -> Element: ...
def diameter_DHV(
    g: Element,
    weight_function: Element | int | str | bool | None,
    check_weight: Element | int | str | bool | None,
) -> Element: ...
def wiener_index(
    g: Element,
    algorithm: str,
    weight_function: Element | int | str | bool | None,
    check_weight: Element | int | str | bool | None,
) -> Element: ...
