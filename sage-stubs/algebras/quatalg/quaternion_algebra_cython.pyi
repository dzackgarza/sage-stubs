from sage.structure.element import Element

def integral_matrix_and_denom_from_rational_quaternions(
    v: Element, reverse: Element | int | str | bool | None
) -> Element: ...
def rational_matrix_from_rational_quaternions(
    v: Element, reverse: Element | int | str | bool | None
) -> Element: ...
def rational_quaternions_from_integral_matrix_and_denom(
    A: Element | int | str | bool | None,
    H: Element | int | str | bool | None,
    d: int,
    reverse: Element | int | str | bool | None,
) -> Element: ...
