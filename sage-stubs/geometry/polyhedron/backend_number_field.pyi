from sage.structure.element import Element

class Polyhedron_number_field(Polyhedron_field, Polyhedron_base_number_field):
    def _init_from_Vrepresentation(
        self,
        vertices: Element | int | str | bool | None,
        rays: Element | int | str | bool | None,
        lines: Element | int | str | bool | None,
        minimize: Element | int | str | bool | None,
        verbose: bool,
    ) -> Element: ...
    def _init_from_Hrepresentation(
        self,
        ieqs: Element | int | str | bool | None,
        eqns: Element | int | str | bool | None,
        minimize: Element | int | str | bool | None,
        verbose: bool,
    ) -> Element: ...

class Polyhedron_base_number_field: ...
class Polyhedron_field: ...
