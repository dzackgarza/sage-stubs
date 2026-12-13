from sage.categories.category import Category
from sage.rings.polynomial.polynomial_ring import PolynomialRing_generic
from sage.rings.ring import Ring
from sage.structure.parent import Parent

def PolynomialRing(
    base_ring: Ring, *args: object, **kwds: object
) -> PolynomialRing_generic: ...
def unpickle_PolynomialRing(
    base_ring: Ring, arg1: object = None, arg2: object = None, sparse: bool = False
) -> PolynomialRing_generic: ...
def polynomial_default_category(
    base_ring_category: Category, n_variables: int
) -> Category: ...
def BooleanPolynomialRing_constructor(
    n: int | None = None, names: object = None, order: str = "lex"
) -> Parent: ...
