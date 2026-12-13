from sage.structure.element import Element

def greedy_is_comparability(
    g: Element,
    no_certificate: Element | int | str | bool | None,
    equivalence_class: Element | int | str | bool | None,
) -> Element: ...
def greedy_is_comparability_with_certificate(
    g: Element, certificate: Element | int | str | bool | None
) -> Element: ...
def is_comparability_MILP(
    g: Element,
    certificate: Element | int | str | bool | None,
    solver: Element | int | str | bool | None,
    verbose: bool,
) -> bool: ...
def is_transitive(
    g: Element, certificate: Element | int | str | bool | None
) -> bool: ...
