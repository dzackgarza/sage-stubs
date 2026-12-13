from sage.structure.element import Element

def line3d(
    points: Element | int | str | bool | None,
    thickness: Element | int | str | bool | None,
    radius: Element | int | str | bool | None,
    arrow_head: Element | int | str | bool | None,
) -> Element: ...
def bezier3d(path: Element | int | str | bool | None) -> Element: ...
def polygon3d(points: Element | int | str | bool | None) -> Element: ...
def polygons3d(
    faces: Element | int | str | bool | None, points: Element | int | str | bool | None
) -> Element: ...
def frame3d(
    lower_left: Element | int | str | bool | None,
    upper_right: Element | int | str | bool | None,
) -> Element: ...
def frame_labels(
    lower_left: Element | int | str | bool | None,
    upper_right: Element | int | str | bool | None,
    label_lower_left: Element | int | str | bool | None,
    label_upper_right: Element | int | str | bool | None,
    eps: Element | int | str | bool | None,
) -> Element: ...
def ruler(
    start: Element | int | str | bool | None,
    end: Element | int | str | bool | None,
    ticks: Element | int | str | bool | None,
    sub_ticks: Element | int | str | bool | None,
    absolute: Element | int | str | bool | None,
    snap: Element | int | str | bool | None,
) -> Element: ...
def ruler_frame(
    lower_left: Element | int | str | bool | None,
    upper_right: Element | int | str | bool | None,
    ticks: Element | int | str | bool | None,
    sub_ticks: Element | int | str | bool | None,
) -> Element: ...
def sphere(
    center: Element | int | str | bool | None, size: Element | int | str | bool | None
) -> Element: ...
def text3d(
    txt: Element | int | str | bool | None, x_y_z: Element | int | str | bool | None
) -> Element: ...
def point3d(v: Element, size: Element | int | str | bool | None) -> Element: ...

class Point(PrimitiveObject):
    def bounding_box(self) -> Element: ...
    def tachyon_repr(
        self, render_params: Element | int | str | bool | None
    ) -> Element: ...
    def obj_repr(self, render_params: Element | int | str | bool | None) -> Element: ...
    def jmol_repr(
        self, render_params: Element | int | str | bool | None
    ) -> Element: ...
    def threejs_repr(
        self, render_params: Element | int | str | bool | None
    ) -> Element: ...
    def stl_binary_repr(
        self, render_params: Element | int | str | bool | None
    ) -> Element: ...

class Line(PrimitiveObject):
    def corners(
        self,
        corner_cutoff: Element | int | str | bool | None,
        max_len: Element | int | str | bool | None,
    ) -> Element: ...

class PrimitiveObject: ...
