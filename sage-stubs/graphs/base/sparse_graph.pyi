from sage.structure.element import Element

class SparseGraph(CGraph):
    def realloc(self, total: Element | int | str | bool | None) -> Element: ...
    def add_arc_label(
        self,
        u: Element | int | str | bool | None,
        v: Element,
        l: Element | int | str | bool | None,
    ) -> Element: ...
    def _test_adjacency_sequence_out(self) -> Element: ...

class SparseGraphBackend(CGraphBackend):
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
    def _iterator_edges(
        self,
        vertices: Element | int | str | bool | None,
        labels: Element | int | str | bool | None,
        modus: Element | int | str | bool | None,
    ) -> Element: ...

class CGraph: ...
class CGraphBackend: ...
