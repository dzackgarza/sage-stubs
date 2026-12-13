from sage.structure.element import Element

class DenseGraph(CGraph):
    def realloc(self, total_verts: Element | int | str | bool | None) -> Element: ...
    def complement(self) -> Element: ...
    def _test_adjacency_sequence_out(self) -> Element: ...

class DenseGraphBackend(CGraphBackend):
    def add_edges(
        self,
        edges: Element | int | str | bool | None,
        directed: Element | int | str | bool | None,
        remove_loops: Element | int | str | bool | None,
    ) -> Element: ...
    def get_edge_label(
        self, u: Element | int | str | bool | None, v: Element
    ) -> Element: ...
    def has_edge(
        self,
        u: Element | int | str | bool | None,
        v: Element,
        l: Element | int | str | bool | None,
    ) -> bool: ...
    def multiple_edges(self, new: Element | int | str | bool | None) -> Element: ...
    def set_edge_label(
        self,
        u: Element | int | str | bool | None,
        v: Element,
        l: Element | int | str | bool | None,
        directed: Element | int | str | bool | None,
    ) -> Element: ...

class CGraph: ...
class CGraphBackend: ...
