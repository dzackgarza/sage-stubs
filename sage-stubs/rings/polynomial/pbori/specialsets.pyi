from sage.rings.polynomial.pbori.pbori import (
    BooleanMonomial,
    BooleanPolynomialRing,
    BooleSet,
)

def all_monomials_of_degree_d_old(
    d: int, variables: object
) -> list[BooleanMonomial]: ...
def all_monomials_of_degree_d(d: int, variables: object) -> list[BooleanMonomial]: ...
def power_set(variables: object) -> list[BooleSet]: ...
def monomial_from_indices(
    ring: BooleanPolynomialRing, indices: object
) -> BooleanMonomial: ...
