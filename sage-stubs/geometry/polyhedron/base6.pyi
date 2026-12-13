from sage.structure.element import Element

class Polyhedron_base6(Polyhedron_base5):
    def plot(
        self,
        point: Element | int | str | bool | None,
        line: Element | int | str | bool | None,
        polygon: Element | int | str | bool | None,
        wireframe: Element | int | str | bool | None,
        fill: Element | int | str | bool | None,
        position: Element | int | str | bool | None,
        orthonormal: Element | int | str | bool | None,
    ) -> Element: ...
    def show(self) -> Element: ...
    def tikz(
        self,
        view: Element | int | str | bool | None,
        angle: Element | int | str | bool | None,
        scale: Element | int | str | bool | None,
        edge_color: Element | int | str | bool | None,
        facet_color: Element | int | str | bool | None,
        opacity: Element | int | str | bool | None,
        vertex_color: Element | int | str | bool | None,
        axis: Element | int | str | bool | None,
        output_type: Element | int | str | bool | None,
    ) -> Element: ...
    def _rich_repr_(
        self, display_manager: Element | int | str | bool | None
    ) -> Element: ...
    def gale_transform(self) -> Element: ...
    def _test_gale_transform(
        self, tester: Element | int | str | bool | None
    ) -> Element: ...
    def projection(self, projection: Element | int | str | bool | None) -> Element: ...
    def render_solid(self) -> Element: ...
    def render_wireframe(self) -> Element: ...
    def schlegel_projection(
        self,
        facet: Element | int | str | bool | None,
        position: Element | int | str | bool | None,
    ) -> Element: ...
    def affine_hull(self) -> Element: ...
    def _affine_hull_projection(self) -> Element: ...
    def affine_hull_projection(
        self,
        as_polyhedron: Element | int | str | bool | None,
        as_affine_map: Element | int | str | bool | None,
        orthogonal: Element | int | str | bool | None,
        orthonormal: Element | int | str | bool | None,
        extend: Element | int | str | bool | None,
        minimal: Element | int | str | bool | None,
        return_all_data: Element | int | str | bool | None,
    ) -> Element: ...
    def _test_affine_hull_projection(
        self, tester: Element | int | str | bool | None, verbose: bool
    ) -> Element: ...
    def affine_hull_manifold(
        self,
        name: str,
        latex_name: Element | int | str | bool | None,
        start_index: Element | int | str | bool | None,
        ambient_space: Element | int | str | bool | None,
        ambient_chart: Element | int | str | bool | None,
        names: str,
    ) -> Element: ...
    def _affine_hull_name_latex_name(
        self, name: str, latex_name: Element | int | str | bool | None
    ) -> Element: ...

class Polyhedron_base5: ...
