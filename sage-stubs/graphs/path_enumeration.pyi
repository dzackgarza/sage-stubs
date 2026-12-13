from sage.structure.element import Element

def all_paths(
    G: Element | int | str | bool | None,
    start: Element | int | str | bool | None,
    end: Element | int | str | bool | None,
    use_multiedges: Element | int | str | bool | None,
    report_edges: Element | int | str | bool | None,
    labels: Element | int | str | bool | None,
) -> Element: ...
def relabeled_weight_function(
    e: Element, wf: Element | int | str | bool | None
) -> Element: ...
def reverse_weight_function(e: Element) -> Element: ...
def tree_path(v: Element) -> Element: ...
def ancestor_idx_func(
    v: Element,
    t: Element | int | str | bool | None,
    target_idx: Element | int | str | bool | None,
) -> Element: ...
def shortest_path_to_green(
    dev: Element | int | str | bool | None,
    exclude_vertices: Element | int | str | bool | None,
    target_idx: Element | int | str | bool | None,
) -> Element: ...
