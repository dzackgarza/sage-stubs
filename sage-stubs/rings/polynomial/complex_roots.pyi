from sage.rings.polynomial.polynomial_element import Polynomial
from sage.rings.real_mpfi import RealIntervalFieldElement
from sage.structure.element import Element

def interval_roots(
    p: Polynomial, rts: list[object], prec: int
) -> list[RealIntervalFieldElement]: ...
def intervals_disjoint(intvs: list[RealIntervalFieldElement]) -> bool: ...
def complex_roots(
    p: Polynomial,
    skip_squarefree: bool = False,
    retval: str = "interval",
    min_prec: int = 0,
) -> list[Element]: ...
