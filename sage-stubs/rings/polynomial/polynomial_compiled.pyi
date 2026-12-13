from sage.structure.element import Element

class CompiledPolynomialFunction:
    def __init__(
        self, coeffs: list[Element] | tuple[Element, ...], algorithm: str = "binary"
    ) -> None: ...
    def __call__(self, x: Element) -> Element: ...
