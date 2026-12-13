from sage.structure.element import Element

def IntervalGraph(
    intervals: Element | int | str | bool | None,
    points_ordered: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def PermutationGraph(
    second_permutation: Element | int | str | bool | None,
    first_permutation: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def ToleranceGraph(
    tolrep: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
    name: str,
) -> Element: ...
def OrthogonalArrayBlockGraph(
    k: int,
    n: int,
    OA: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def IntersectionGraph(
    S: Element | int | str | bool | None, immutable: Element | int | str | bool | None
) -> Element: ...
