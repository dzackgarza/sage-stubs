from sage.structure.element import Element

def arrow(
    tailpoint: Element | int | str | bool | None,
    headpoint: Element | int | str | bool | None,
) -> Element: ...
def arrow2d(
    tailpoint: Element | int | str | bool | None,
    headpoint: Element | int | str | bool | None,
    path: Element | int | str | bool | None,
) -> Element: ...

class CurveArrow(GraphicPrimitive):
    def get_minmax_data(self) -> Element: ...
    def _allowed_options(self) -> Element: ...
    def _repr_(self) -> str: ...
    def _render_on_subplot(
        self, subplot: Element | int | str | bool | None
    ) -> Element: ...

class Arrow(GraphicPrimitive):
    def _plot3d_options(
        self, options: Element | int | str | bool | None
    ) -> Element: ...
    def plot3d(
        self,
        ztail: Element | int | str | bool | None,
        zhead: Element | int | str | bool | None,
    ) -> Element: ...

class GraphicPrimitive: ...
