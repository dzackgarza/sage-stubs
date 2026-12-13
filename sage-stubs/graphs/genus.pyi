from sage.structure.element import Element

class simple_connected_genus_backtracker:
    def get_embedding(self) -> Element: ...
    def genus(
        self,
        style: Element | int | str | bool | None,
        cutoff: Element | int | str | bool | None,
        record_embedding: Element | int | str | bool | None,
    ) -> Element: ...
    def simple_connected_graph_genus(
        self,
        G: Element | int | str | bool | None,
        set_embedding: Element | int | str | bool | None,
        check: bool,
        minimal: Element | int | str | bool | None,
    ) -> Element: ...
