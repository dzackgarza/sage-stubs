from sage.structure.element import Element
from sage.structure.sage_object import SageObject

def cyclic_sort_vertices_2d(Vlist: Element | int | str | bool | None) -> Element: ...
def projection_func_identity(x: Element) -> Element: ...

class ProjectionFuncStereographic: ...
class ProjectionFuncSchlegel: ...

class Projection(SageObject):
    def _repr_(self) -> str: ...
    def identity(self) -> Element: ...
    def stereographic(
        self, projection_point: Element | int | str | bool | None
    ) -> Element: ...
    def schlegel(
        self,
        facet: Element | int | str | bool | None,
        position: Element | int | str | bool | None,
    ) -> Element: ...
    def coord_index_of(self, v: Element) -> Element: ...
    def coord_indices_of(
        self, v_list: Element | int | str | bool | None
    ) -> Element: ...
    def coordinates_of(
        self, coord_index_list: Element | int | str | bool | None
    ) -> Element: ...
    def _init_dimension(self) -> Element: ...
    def _init_from_2d(
        self, polyhedron: Element | int | str | bool | None
    ) -> Element: ...
    def _init_from_3d(
        self, polyhedron: Element | int | str | bool | None
    ) -> Element: ...
    def _init_points(
        self, polyhedron: Element | int | str | bool | None
    ) -> Element: ...
    def _init_lines_arrows(
        self, polyhedron: Element | int | str | bool | None
    ) -> Element: ...
    def _init_area_2d(
        self, polyhedron: Element | int | str | bool | None
    ) -> Element: ...
    def _init_solid_3d(
        self, polyhedron: Element | int | str | bool | None
    ) -> Element: ...
    def render_points_1d(self) -> Element: ...
    def render_line_1d(self) -> Element: ...
    def render_points_2d(self) -> Element: ...
    def render_outline_2d(self) -> Element: ...
    def render_fill_2d(self) -> Element: ...
    def render_vertices_3d(self) -> Element: ...
    def render_wireframe_3d(self) -> Element: ...
    def render_solid_3d(self) -> Element: ...
    def render_0d(
        self,
        point_opts: Element | int | str | bool | None,
        line_opts: Element | int | str | bool | None,
        polygon_opts: Element | int | str | bool | None,
    ) -> Element: ...
    def render_1d(
        self,
        point_opts: Element | int | str | bool | None,
        line_opts: Element | int | str | bool | None,
        polygon_opts: Element | int | str | bool | None,
    ) -> Element: ...
    def render_2d(
        self,
        point_opts: Element | int | str | bool | None,
        line_opts: Element | int | str | bool | None,
        polygon_opts: Element | int | str | bool | None,
    ) -> Element: ...
    def render_3d(
        self,
        point_opts: Element | int | str | bool | None,
        line_opts: Element | int | str | bool | None,
        polygon_opts: Element | int | str | bool | None,
    ) -> Element: ...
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
    def _tikz_2d(
        self,
        scale: Element | int | str | bool | None,
        edge_color: Element | int | str | bool | None,
        facet_color: Element | int | str | bool | None,
        opacity: Element | int | str | bool | None,
        vertex_color: Element | int | str | bool | None,
        axis: Element | int | str | bool | None,
    ) -> Element: ...
    def _tikz_2d_in_3d(
        self,
        view: Element | int | str | bool | None,
        angle: Element | int | str | bool | None,
        scale: Element | int | str | bool | None,
        edge_color: Element | int | str | bool | None,
        facet_color: Element | int | str | bool | None,
        opacity: Element | int | str | bool | None,
        vertex_color: Element | int | str | bool | None,
        axis: Element | int | str | bool | None,
    ) -> Element: ...
    def _tikz_3d_in_3d(
        self,
        view: Element | int | str | bool | None,
        angle: Element | int | str | bool | None,
        scale: Element | int | str | bool | None,
        edge_color: Element | int | str | bool | None,
        facet_color: Element | int | str | bool | None,
        opacity: Element | int | str | bool | None,
        vertex_color: Element | int | str | bool | None,
        axis: Element | int | str | bool | None,
    ) -> Element: ...
    def _front_back_facets(
        self, projection_vector: Element | int | str | bool | None
    ) -> Element: ...
