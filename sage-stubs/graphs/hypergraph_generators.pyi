from sage.structure.element import Element

class HypergraphGenerators:
    def nauty(
        self,
        number_of_sets: Element | int | str | bool | None,
        number_of_vertices: Element | int | str | bool | None,
        multiple_sets: Element | int | str | bool | None,
        vertex_min_degree: Element | int | str | bool | None,
        vertex_max_degree: Element | int | str | bool | None,
        set_max_size: Element | int | str | bool | None,
        set_min_size: Element | int | str | bool | None,
        regular: Element | int | str | bool | None,
        uniform: Element | int | str | bool | None,
        max_intersection: Element | int | str | bool | None,
        connected: Element | int | str | bool | None,
        debug: Element | int | str | bool | None,
        options: Element | int | str | bool | None,
    ) -> Element: ...
    def CompleteUniform(self, n: int, k: int) -> Element: ...
    def UniformRandomUniform(self, n: int, k: int, m: int) -> Element: ...
    def BinomialRandomUniform(self, n: int, k: int, p: int) -> Element: ...
