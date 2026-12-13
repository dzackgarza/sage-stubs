from sage.structure.element import Element

def is_connected(
    G: Element | int | str | bool | None,
    forbidden_vertices: Element | int | str | bool | None,
) -> bool: ...
def connected_components(
    G: Element | int | str | bool | None,
    sort: Element | int | str | bool | None,
    key: Element | int | str | bool | None,
    forbidden_vertices: Element | int | str | bool | None,
) -> Element: ...
def number_of_connected_components(
    G: Element | int | str | bool | None,
    forbidden_vertices: Element | int | str | bool | None,
) -> int: ...
def connected_components_subgraphs(
    G: Element | int | str | bool | None,
    forbidden_vertices: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def connected_components_sizes(
    G: Element | int | str | bool | None,
    forbidden_vertices: Element | int | str | bool | None,
) -> Element: ...
def blocks_and_cuts_tree(
    G: Element | int | str | bool | None,
    forbidden_vertices: Element | int | str | bool | None,
) -> Element: ...
def is_biconnected(
    G: Element | int | str | bool | None,
    forbidden_vertices: Element | int | str | bool | None,
) -> bool: ...
def biconnected_components(
    G: Element | int | str | bool | None,
    forbidden_vertices: Element | int | str | bool | None,
) -> Element: ...
def number_of_biconnected_components(
    G: Element | int | str | bool | None,
    forbidden_vertices: Element | int | str | bool | None,
) -> int: ...
def is_edge_cut(
    G: Element | int | str | bool | None, edges: Element | int | str | bool | None
) -> bool: ...
def is_cut_edge(
    G: Element | int | str | bool | None,
    u: Element | int | str | bool | None,
    v: Element,
    label: str,
) -> bool: ...
def is_vertex_cut(
    G: Element | int | str | bool | None,
    cut: Element | int | str | bool | None,
    weak: Element | int | str | bool | None,
) -> bool: ...
def is_cut_vertex(
    G: Element | int | str | bool | None,
    u: Element | int | str | bool | None,
    weak: Element | int | str | bool | None,
) -> bool: ...
def minimal_separators(
    G: Element | int | str | bool | None,
    forbidden_vertices: Element | int | str | bool | None,
) -> Element: ...
def is_strongly_connected(G: Element | int | str | bool | None) -> bool: ...
def strongly_connected_components_digraph(
    G: Element | int | str | bool | None, keep_labels: Element | int | str | bool | None
) -> Element: ...
def strongly_connected_components_subgraphs(
    G: Element | int | str | bool | None, immutable: Element | int | str | bool | None
) -> Element: ...
def strongly_connected_component_containing_vertex(
    G: Element | int | str | bool | None, v: Element
) -> Element: ...
def strong_articulation_points(G: Element | int | str | bool | None) -> Element: ...
def bridges(
    G: Element | int | str | bool | None, labels: Element | int | str | bool | None
) -> Element: ...
def spqr_tree_to_graph(T: Element | int | str | bool | None) -> Element: ...

class _Component: ...

class TriconnectivitySPQR:
    def print_triconnected_components(self) -> Element: ...
    def get_triconnected_components(self) -> Element: ...
    def get_spqr_tree(self) -> Element: ...
    def is_triconnected(self, G: Element | int | str | bool | None) -> bool: ...
