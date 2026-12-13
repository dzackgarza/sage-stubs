from sage.structure.element import Element

def all_cycles_iterator(
    self: Element | int | str | bool | None,
    starting_vertices: Element | int | str | bool | None,
    simple: Element | int | str | bool | None,
    rooted: Element | int | str | bool | None,
    max_length: Element | int | str | bool | None,
    trivial: Element | int | str | bool | None,
    weight_function: Element | int | str | bool | None,
    by_weight: Element | int | str | bool | None,
    check_weight: Element | int | str | bool | None,
    report_weight: Element | int | str | bool | None,
    algorithm: str,
) -> Element: ...
def all_simple_cycles(
    self: Element | int | str | bool | None,
    starting_vertices: Element | int | str | bool | None,
    rooted: Element | int | str | bool | None,
    max_length: Element | int | str | bool | None,
    trivial: Element | int | str | bool | None,
    weight_function: Element | int | str | bool | None,
    by_weight: Element | int | str | bool | None,
    check_weight: Element | int | str | bool | None,
    report_weight: Element | int | str | bool | None,
    algorithm: str,
) -> Element: ...
