from sage.rings.polynomial.pbori.pbori import BooleanPolynomial, BooleanPolynomialRing

class RingMap:
    def __init__(
        self, to_ring: BooleanPolynomialRing, from_ring: BooleanPolynomialRing
    ) -> None: ...
    def __call__(self, poly: BooleanPolynomial) -> BooleanPolynomial: ...
    def invert(self, poly: BooleanPolynomial) -> BooleanPolynomial: ...

def combine(reductors: object, p: object, reduce: object = None) -> list[object]: ...
def llredsb_Cudd_style(polys: object) -> list[object]: ...
def ll_encode(
    polys: object,
    reduce: bool = False,
    prot: bool = False,
    reduce_by_linear: bool = True,
) -> list[object]: ...
def eliminate(
    polys: object,
    on_the_fly: bool = False,
    prot: bool = False,
    reduction_function: object = None,
    reduce_by_linear: bool = True,
) -> list[object]: ...
def construct_map_by_indices(
    to_ring: BooleanPolynomialRing, idx_mapping: object
) -> RingMap: ...
def eliminate_ll_ranked(
    ll_system: object,
    to_reduce: object,
    reduction_function: object = None,
    reduce_by_linear: bool = True,
) -> list[object]: ...
