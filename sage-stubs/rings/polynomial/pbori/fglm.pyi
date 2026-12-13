from sage.rings.polynomial.pbori.pbori import BooleanMonomial, BooleanPolynomialRing

def _fglm(
    I: object, from_ring: BooleanPolynomialRing, to_ring: BooleanPolynomialRing
) -> list[object]: ...
def fglm(
    I: object, from_ring: BooleanPolynomialRing, to_ring: BooleanPolynomialRing
) -> list[object]: ...
def vars_real_divisors(
    monomial: BooleanMonomial, monomial_set: object
) -> list[BooleanMonomial]: ...
def m_k_plus_one(
    completed_elements: object, variables: object
) -> list[BooleanMonomial]: ...
