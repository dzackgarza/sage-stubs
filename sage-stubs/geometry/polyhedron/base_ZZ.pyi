from sage.structure.element import Element

class Polyhedron_ZZ(Polyhedron_QQ):
    def is_lattice_polytope(self) -> bool: ...
    def _ehrhart_polynomial_latte(
        self,
        verbose: bool,
        dual: Element | int | str | bool | None,
        irrational_primal: Element | int | str | bool | None,
        irrational_all_primal: Element | int | str | bool | None,
        maxdet: Element | int | str | bool | None,
        no_decomposition: Element | int | str | bool | None,
        compute_vertex_cones: Element | int | str | bool | None,
        smith_form: Element | int | str | bool | None,
        dualization: Element | int | str | bool | None,
        triangulation: Element | int | str | bool | None,
        triangulation_max_height: Element | int | str | bool | None,
    ) -> Element: ...
    def _ehrhart_polynomial_normaliz(self, variable: str) -> Element: ...
    def ehrhart_polynomial(
        self,
        engine: Element | int | str | bool | None,
        variable: str,
        verbose: bool,
        dual: Element | int | str | bool | None,
        irrational_primal: Element | int | str | bool | None,
        irrational_all_primal: Element | int | str | bool | None,
        maxdet: Element | int | str | bool | None,
        no_decomposition: Element | int | str | bool | None,
        compute_vertex_cones: Element | int | str | bool | None,
        smith_form: Element | int | str | bool | None,
        dualization: Element | int | str | bool | None,
        triangulation: Element | int | str | bool | None,
        triangulation_max_height: Element | int | str | bool | None,
    ) -> Element: ...
    def polar(self) -> Element: ...
    def is_reflexive(self) -> bool: ...
    def is_terminal(self) -> bool: ...
    def has_IP_property(self) -> bool: ...
    def fibration_generator(
        self, dim: Element | int | str | bool | None
    ) -> Element: ...
    def find_translation(
        self, translated_polyhedron: Element | int | str | bool | None
    ) -> Element: ...
    def _subpoly_parallel_facets(self) -> Element: ...
    def minkowski_decompositions(self) -> tuple[Element, ...]: ...
    def normal_form(
        self, algorithm: str, permutation: Element | int | str | bool | None
    ) -> Element: ...

class Polyhedron_QQ: ...
