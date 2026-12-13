from sage.structure.element import Element
from sage.structure.sage_object import SageObject

def tostr(
    s: int,
    length: Element | int | str | bool | None,
    out_type: Element | int | str | bool | None,
) -> Element: ...

type _BuiltinStr = str

class Tachyon(WithEqualityById, SageObject):
    def save_image(
        self, filename: Element | int | _BuiltinStr | bool | None
    ) -> Element: ...
    def _rich_repr_(
        self, display_manager: Element | int | _BuiltinStr | bool | None
    ) -> Element: ...
    def show(self) -> Element: ...
    def _res(self) -> Element: ...
    def _camera(self) -> Element: ...
    def str(self) -> Element: ...
    def light(
        self,
        center: Element | int | _BuiltinStr | bool | None,
        radius: Element | int | _BuiltinStr | bool | None,
        color: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def texfunc(
        self,
        type: Element | int | _BuiltinStr | bool | None,
        center: Element | int | _BuiltinStr | bool | None,
        rotate: Element | int | _BuiltinStr | bool | None,
        scale: Element | int | _BuiltinStr | bool | None,
        imagefile: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def texture(
        self,
        name: _BuiltinStr,
        ambient: Element | int | _BuiltinStr | bool | None,
        diffuse: Element | int | _BuiltinStr | bool | None,
        specular: Element | int | _BuiltinStr | bool | None,
        opacity: Element | int | _BuiltinStr | bool | None,
        color: Element | int | _BuiltinStr | bool | None,
        texfunc: Element | int | _BuiltinStr | bool | None,
        phong: Element | int | _BuiltinStr | bool | None,
        phongsize: Element | int | _BuiltinStr | bool | None,
        phongtype: Element | int | _BuiltinStr | bool | None,
        imagefile: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def texture_recolor(
        self, name: _BuiltinStr, colors: Element | int | _BuiltinStr | bool | None
    ) -> Element: ...
    def sphere(
        self,
        center: Element | int | _BuiltinStr | bool | None,
        radius: Element | int | _BuiltinStr | bool | None,
        texture: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def ring(
        self,
        center: Element | int | _BuiltinStr | bool | None,
        normal: Element | int | _BuiltinStr | bool | None,
        inner: Element | int | _BuiltinStr | bool | None,
        outer: Element | int | _BuiltinStr | bool | None,
        texture: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def cylinder(
        self,
        center: Element | int | _BuiltinStr | bool | None,
        axis: Element | int | _BuiltinStr | bool | None,
        radius: Element | int | _BuiltinStr | bool | None,
        texture: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def plane(
        self,
        center: Element | int | _BuiltinStr | bool | None,
        normal: Element | int | _BuiltinStr | bool | None,
        texture: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def axis_aligned_box(
        self,
        min_p: Element | int | _BuiltinStr | bool | None,
        max_p: Element | int | _BuiltinStr | bool | None,
        texture: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def fcylinder(
        self,
        base: Element | int | _BuiltinStr | bool | None,
        apex: Element | int | _BuiltinStr | bool | None,
        radius: Element | int | _BuiltinStr | bool | None,
        texture: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def triangle(
        self,
        vertex_1: Element | int | _BuiltinStr | bool | None,
        vertex_2: Element | int | _BuiltinStr | bool | None,
        vertex_3: Element | int | _BuiltinStr | bool | None,
        texture: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def smooth_triangle(
        self,
        vertex_1: Element | int | _BuiltinStr | bool | None,
        vertex_2: Element | int | _BuiltinStr | bool | None,
        vertex_3: Element | int | _BuiltinStr | bool | None,
        normal_1: Element | int | _BuiltinStr | bool | None,
        normal_2: Element | int | _BuiltinStr | bool | None,
        normal_3: Element | int | _BuiltinStr | bool | None,
        texture: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def fractal_landscape(
        self,
        res: Element | int | _BuiltinStr | bool | None,
        scale: Element | int | _BuiltinStr | bool | None,
        center: Element | int | _BuiltinStr | bool | None,
        texture: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def plot(
        self,
        f: Element,
        xmin_xmax: Element | int | _BuiltinStr | bool | None,
        ymin_ymax: Element | int | _BuiltinStr | bool | None,
        texture: Element | int | _BuiltinStr | bool | None,
        grad_f: Element | int | _BuiltinStr | bool | None,
        max_bend: Element | int | _BuiltinStr | bool | None,
        max_depth: Element | int | _BuiltinStr | bool | None,
        initial_depth: Element | int | _BuiltinStr | bool | None,
        num_colors: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def parametric_plot(
        self,
        f: Element,
        t_0: Element | int | _BuiltinStr | bool | None,
        t_f: Element | int | _BuiltinStr | bool | None,
        tex: Element | int | _BuiltinStr | bool | None,
        r: int,
        cylinders: Element | int | _BuiltinStr | bool | None,
        min_depth: Element | int | _BuiltinStr | bool | None,
        max_depth: Element | int | _BuiltinStr | bool | None,
        e_rel: Element | int | _BuiltinStr | bool | None,
        e_abs: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...

class Light: ...
class Texfunc: ...

class Texture:
    def recolor(
        self, name: _BuiltinStr, color: Element | int | _BuiltinStr | bool | None
    ) -> Element: ...

class Sphere: ...
class Ring: ...
class FractalLandscape: ...
class Cylinder: ...
class Plane: ...
class FCylinder: ...
class Axis_aligned_box: ...
class TachyonTriangle(Triangle): ...
class TachyonSmoothTriangle(SmoothTriangle): ...

class TachyonTriangleFactory(TriangleFactory):
    def get_colors(self, list: Element | int | str | bool | None) -> Element: ...

class ParametricPlot:
    def _plot_step(
        self,
        depth: Element | int | _BuiltinStr | bool | None,
        t_0: Element | int | _BuiltinStr | bool | None,
        t_f: Element | int | _BuiltinStr | bool | None,
        f_0: Element | int | _BuiltinStr | bool | None,
        f_f: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...
    def tol(
        self,
        est: Element | int | _BuiltinStr | bool | None,
        val: Element | int | _BuiltinStr | bool | None,
    ) -> Element: ...

class SmoothTriangle: ...
class Triangle: ...
class TriangleFactory: ...
class WithEqualityById: ...
