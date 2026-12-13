from sage.structure.element import Element

def hyperbolic_arc(
    a: Element, b: Element, model: Element | int | str | bool | None
) -> Element: ...

class HyperbolicArcCore(BezierPath):
    def _bezier_path(
        self,
        z0: Element | int | str | bool | None,
        z1: Element | int | str | bool | None,
        model: Element | int | str | bool | None,
        first: Element | int | str | bool | None,
    ) -> Element: ...

class HyperbolicArc(HyperbolicArcCore):
    def _repr_(self) -> str: ...

class BezierPath: ...
