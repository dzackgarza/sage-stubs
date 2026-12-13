from sage.structure.element import Element

class VertexInfo: ...

class MarchingCubes:
    def finish(self) -> Element: ...

class MarchingCubesTriangles(MarchingCubes):
    def process_slice(
        self, x: Element, slice: Element | int | str | bool | None
    ) -> Element: ...
    def _update_yz_vertices(
        self,
        x: Element,
        _prev: Element | int | str | bool | None,
        _cur: Element | int | str | bool | None,
        _next: Element | int | str | bool | None,
    ) -> Element: ...
    def _update_x_vertices(
        self,
        x: Element,
        _prev: Element | int | str | bool | None,
        _left: Element | int | str | bool | None,
        _right: Element | int | str | bool | None,
        _next: Element | int | str | bool | None,
    ) -> Element: ...
    def process_cubes(
        self,
        _left: Element | int | str | bool | None,
        _right: Element | int | str | bool | None,
    ) -> Element: ...
    def add_triangle(
        self,
        v1: Element | int | str | bool | None,
        v2: Element | int | str | bool | None,
        v3: Element | int | str | bool | None,
    ) -> Element: ...
    def render_implicit(
        self,
        f: Element,
        xrange: Element | int | str | bool | None,
        yrange: Element | int | str | bool | None,
        zrange: Element | int | str | bool | None,
        plot_points: Element | int | str | bool | None,
        cube_marchers: Element | int | str | bool | None,
    ) -> Element: ...

class ImplicitSurface(IndexFaceSet):
    def bounding_box(self) -> Element: ...
    def obj_repr(self, render_params: Element | int | str | bool | None) -> Element: ...
    def tachyon_repr(
        self, render_params: Element | int | str | bool | None
    ) -> Element: ...
    def jmol_repr(
        self, render_params: Element | int | str | bool | None
    ) -> Element: ...
    def json_repr(
        self, render_params: Element | int | str | bool | None
    ) -> Element: ...
    def threejs_repr(
        self, render_params: Element | int | str | bool | None
    ) -> Element: ...
    def triangulate(self, force: Element | int | str | bool | None) -> Element: ...

class IndexFaceSet: ...
