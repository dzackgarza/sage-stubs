from sage.rings.polynomial.polynomial_element import Polynomial
from sage.rings.polynomial.skew_polynomial_element import SkewPolynomial_generic_dense
from sage.structure.element import Element
from sage.structure.parent import Parent

class SkewPolynomial_finite_order_dense(SkewPolynomial_generic_dense):
    def __init__(
        self,
        parent: Parent,
        x: object = None,
        check: bool = True,
        construct: bool = False,
        **kwds: object,
    ) -> None: ...
    def reduced_trace(
        self, var: str | bool | None = None
    ) -> Polynomial | list[Element]: ...
    def reduced_norm(
        self, var: str | bool | None = None
    ) -> Polynomial | list[Element]: ...
    def reduced_charpoly(
        self, var: str | tuple[str, str] | None = None
    ) -> Polynomial: ...
    def is_central(self) -> bool: ...
    def bound(self) -> Polynomial | SkewPolynomial_finite_order_dense: ...
    def optimal_bound(self) -> Polynomial: ...
