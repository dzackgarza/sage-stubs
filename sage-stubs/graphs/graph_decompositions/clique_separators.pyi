from sage.structure.element import Element

def make_tree(
    atoms: Element | int | str | bool | None, cliques: Element | int | str | bool | None
) -> Element: ...
def make_labelled_rooted_tree(
    atoms: Element | int | str | bool | None, cliques: Element | int | str | bool | None
) -> Element: ...
def to_tree(i: int, n: int) -> Element: ...
def atoms_and_clique_separators(
    G: Element | int | str | bool | None,
    tree: Element | int | str | bool | None,
    rooted_tree: Element | int | str | bool | None,
    separators: Element | int | str | bool | None,
) -> Element: ...
