from sage.structure.element import Element

def ChessboardGraphGenerator(
    dim_list: Element | int | str | bool | None,
    rook: Element | int | str | bool | None,
    rook_radius: Element | int | str | bool | None,
    bishop: Element | int | str | bool | None,
    bishop_radius: Element | int | str | bool | None,
    knight: Element | int | str | bool | None,
    knight_x: Element | int | str | bool | None,
    knight_y: Element | int | str | bool | None,
    relabel: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def QueenGraph(
    dim_list: Element | int | str | bool | None,
    radius: Element | int | str | bool | None,
    relabel: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def KingGraph(
    dim_list: Element | int | str | bool | None,
    radius: Element | int | str | bool | None,
    relabel: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def KnightGraph(
    dim_list: Element | int | str | bool | None,
    one: Element | int | str | bool | None,
    two: Element | int | str | bool | None,
    relabel: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def RookGraph(
    dim_list: Element | int | str | bool | None,
    radius: Element | int | str | bool | None,
    relabel: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
def BishopGraph(
    dim_list: Element | int | str | bool | None,
    radius: Element | int | str | bool | None,
    relabel: Element | int | str | bool | None,
    immutable: Element | int | str | bool | None,
) -> Element: ...
