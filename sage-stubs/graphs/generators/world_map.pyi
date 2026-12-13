from sage.structure.element import Element

def AfricaMap(
    continental: Element | int | str | bool | None,
    year: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def EuropeMap(
    continental: Element | int | str | bool | None,
    year: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def USAMap(
    continental: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def WorldMap(immutable: Element | int | str | bool | None) -> Element: ...
