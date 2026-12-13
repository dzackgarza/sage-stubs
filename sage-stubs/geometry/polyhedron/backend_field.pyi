from sage.structure.element import Element

class Polyhedron_field(Polyhedron_base):
    def _is_zero(self, x: Element) -> Element: ...
    def _is_nonneg(self, x: Element) -> Element: ...
    def _is_positive(self, x: Element) -> Element: ...
    def _init_from_Vrepresentation_and_Hrepresentation(
        self,
        Vrep: Element | int | str | bool | None,
        Hrep: Element | int | str | bool | None,
    ) -> Element: ...
    def _init_from_Vrepresentation(
        self,
        vertices: Element | int | str | bool | None,
        rays: Element | int | str | bool | None,
        lines: Element | int | str | bool | None,
        minimize: Element | int | str | bool | None,
        verbose: bool,
        internal_base_ring: Element | int | str | bool | None,
    ) -> Element: ...
    def _init_from_Hrepresentation(
        self,
        ieqs: Element | int | str | bool | None,
        eqns: Element | int | str | bool | None,
        minimize: Element | int | str | bool | None,
        verbose: bool,
        internal_base_ring: Element | int | str | bool | None,
    ) -> Element: ...
    def _init_Vrepresentation(
        self,
        vertices: Element | int | str | bool | None,
        rays: Element | int | str | bool | None,
        lines: Element | int | str | bool | None,
    ) -> Element: ...
    def _init_Vrepresentation_backend(
        self, Vrep: Element | int | str | bool | None
    ) -> Element: ...
    def _init_Hrepresentation(
        self,
        inequalities: Element | int | str | bool | None,
        equations: Element | int | str | bool | None,
    ) -> Element: ...
    def _init_Hrepresentation_backend(
        self, Hrep: Element | int | str | bool | None
    ) -> Element: ...
    def _init_empty_polyhedron(self) -> Element: ...

class Polyhedron_base: ...
