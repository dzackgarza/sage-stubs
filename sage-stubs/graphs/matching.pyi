from sage.structure.element import Element

def has_perfect_matching(
    G: Element | int | str | bool | None,
    algorithm: str,
    solver: Element | int | str | bool | None,
    verbose: bool,
) -> bool: ...
def is_bicritical(
    G: Element | int | str | bool | None,
    matching: Element | int | str | bool | None,
    algorithm: str,
    coNP_certificate: Element | int | str | bool | None,
    solver: Element | int | str | bool | None,
    verbose: bool,
) -> bool: ...
def is_factor_critical(
    G: Element | int | str | bool | None,
    matching: Element | int | str | bool | None,
    algorithm: str,
    solver: Element | int | str | bool | None,
    verbose: bool,
) -> bool: ...
def is_matching_covered(
    G: Element | int | str | bool | None,
    matching: Element | int | str | bool | None,
    algorithm: str,
    coNP_certificate: Element | int | str | bool | None,
    solver: Element | int | str | bool | None,
    verbose: bool,
) -> bool: ...
def matching(
    G: Element | int | str | bool | None,
    value_only: Element | int | str | bool | None,
    algorithm: str,
    use_edge_labels: Element | int | str | bool | None,
    solver: Element | int | str | bool | None,
    verbose: bool,
) -> Element: ...
def perfect_matchings(
    G: Element | int | str | bool | None, labels: Element | int | str | bool | None
) -> Element: ...
def M_alternating_even_mark(
    G: Element | int | str | bool | None,
    vertex: Element | int | str | bool | None,
    matching: Element | int | str | bool | None,
) -> Element: ...
