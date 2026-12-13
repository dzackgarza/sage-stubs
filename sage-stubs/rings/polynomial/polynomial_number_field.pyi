from sage.rings.polynomial.polynomial_element import Polynomial
from sage.rings.polynomial.polynomial_element_generic import (
    Polynomial_generic_dense_field,
)
from sage.structure.parent import Parent

class Polynomial_absolute_number_field_dense(Polynomial_generic_dense_field):
    def __init__(
        self,
        parent: Parent,
        x: object = None,
        check: bool = True,
        is_gen: bool = False,
        construct: bool = False,
    ) -> None: ...
    def gcd(self, other: Polynomial) -> Polynomial_absolute_number_field_dense: ...

class Polynomial_relative_number_field_dense(Polynomial_generic_dense_field):
    def __init__(
        self,
        parent: Parent,
        x: object = None,
        check: bool = True,
        is_gen: bool = False,
        construct: bool = False,
    ) -> None: ...
    def gcd(self, other: Polynomial) -> Polynomial_relative_number_field_dense: ...
