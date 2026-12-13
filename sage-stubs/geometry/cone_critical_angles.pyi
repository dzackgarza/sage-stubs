from sage.structure.element import Element
from sage.structure.parent import Parent

def gevp_licis(G: Element | int | str | bool | None) -> Element: ...
def solve_gevp_zero(
    M: Element | int | str | bool | None,
    I: Element | int | str | bool | None,
    J: Element | int | str | bool | None,
) -> Element: ...
def solve_gevp_nonzero(
    GG: Element | int | str | bool | None,
    HH: Element | int | str | bool | None,
    M: Element | int | str | bool | None,
    I: Element | int | str | bool | None,
    J: Element | int | str | bool | None,
) -> Element: ...
def compute_gevp_M(
    gs: Element | int | str | bool | None, hs: Element | int | str | bool | None
) -> Element: ...
def check_gevp_feasibility(
    cos_theta: Element | int | str | bool | None,
    xi: Element | int | str | bool | None,
    eta: Element | int | str | bool | None,
    G_I: Element | int | str | bool | None,
    G_I_c_T: Element | int | str | bool | None,
    H_J: Element | int | str | bool | None,
    H_J_c_T: Element | int | str | bool | None,
    epsilon: Element | int | str | bool | None,
) -> Element: ...
def max_angle(
    P: Parent,
    Q: Element | int | str | bool | None,
    exact: Element | int | str | bool | None,
    epsilon: Element | int | str | bool | None,
) -> Element: ...
