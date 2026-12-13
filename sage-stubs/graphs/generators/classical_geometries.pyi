from sage.structure.element import Element

def SymplecticPolarGraph(
    d: int, q: int, algorithm: str, immutable: Element | int | str | bool | None
) -> Element: ...
def AffineOrthogonalPolarGraph(
    d: int,
    q: int,
    sign: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def OrthogonalPolarGraph(
    m: int,
    q: int,
    sign: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def NonisotropicOrthogonalPolarGraph(
    m: int,
    q: int,
    sign: Element | int | str | bool | None,
    perp: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def UnitaryPolarGraph(
    m: int, q: int, algorithm: str, immutable: Element | int | str | bool | None
) -> Element: ...
def NonisotropicUnitaryPolarGraph(
    m: int, q: int, immutable: Element | int | str | bool | None
) -> Element: ...
def UnitaryDualPolarGraph(
    m: int, q: int, immutable: Element | int | str | bool | None
) -> Element: ...
def SymplecticDualPolarGraph(
    m: int, q: int, immutable: Element | int | str | bool | None
) -> Element: ...
def TaylorTwographDescendantSRG(
    q: int,
    clique_partition: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def TaylorTwographSRG(
    q: int, immutable: Element | int | str | bool | None
) -> Element: ...
def AhrensSzekeresGeneralizedQuadrangleGraph(
    q: int,
    dual: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def T2starGeneralizedQuadrangleGraph(
    q: int,
    dual: Element | int | str | bool | None,
    hyperoval: Element | int | str | bool | None,
    field: Element | int | str | bool | None,
    check_hyperoval: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def HaemersGraph(
    q: int,
    hyperoval: Element | int | str | bool | None,
    hyperoval_matching: Element | int | str | bool | None,
    field: Element | int | str | bool | None,
    check_hyperoval: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def CossidentePenttilaGraph(
    q: int, immutable: Element | int | str | bool | None
) -> Element: ...
def Nowhere0WordsTwoWeightCodeGraph(
    q: int,
    hyperoval: Element | int | str | bool | None,
    field: Element | int | str | bool | None,
    check_hyperoval: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def OrthogonalDualPolarGraph(
    e: Element, d: int, q: int, immutable: Element | int | str | bool | None
) -> Element: ...
