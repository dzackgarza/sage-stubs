from sage.rings.polynomial.pbori.pbori import BooleanPolynomial

def gen_random_poly(
    ring: object, l: int, deg: int, vars_set: object, seed: int = 123
) -> BooleanPolynomial: ...
def sparse_random_system(
    ring: object,
    number_of_polynomials: int,
    variables_per_polynomial: int,
    degree: int,
    random_seed: int = 123,
    **kwds: object,
) -> list[BooleanPolynomial]: ...
def sparse_random_system_data_file_content(
    number_of_variables: int, **kwds: object
) -> str: ...
