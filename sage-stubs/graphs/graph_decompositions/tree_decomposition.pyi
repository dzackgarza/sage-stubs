from sage.structure.element import Element

def is_valid_tree_decomposition(
    G: Element | int | str | bool | None, T: Element | int | str | bool | None
) -> bool: ...
def reduced_tree_decomposition(T: Element | int | str | bool | None) -> Element: ...
def get_ancestor(
    ancestor: Element | int | str | bool | None, u: Element | int | str | bool | None
) -> Element: ...
def width_of_tree_decomposition(
    G: Element | int | str | bool | None,
    T: Element | int | str | bool | None,
    check: bool,
) -> Element: ...
def treewidth(
    g: Element,
    k: int,
    kmin: Element | int | str | bool | None,
    certificate: Element | int | str | bool | None,
    algorithm: str,
    nice: Element | int | str | bool | None,
) -> Element: ...
def rec(
    cut: Element | int | str | bool | None, cc: Element | int | str | bool | None
) -> Element: ...
def make_nice_tree_decomposition(
    graph: Element | int | str | bool | None,
    tree_decomp: Element | int | str | bool | None,
) -> Element: ...
def add_path_of_intro_nodes(
    u: Element | int | str | bool | None, v: Element
) -> Element: ...
def add_path_of_forget_nodes(
    u: Element | int | str | bool | None, v: Element
) -> Element: ...
def label_nice_tree_decomposition(
    nice_TD: Element | int | str | bool | None,
    root: Element | int | str | bool | None,
    directed: Element | int | str | bool | None,
) -> Element: ...
def length_of_tree_decomposition(
    G: Element | int | str | bool | None,
    T: Element | int | str | bool | None,
    check: bool,
) -> Element: ...
def treelength_lowerbound(G: Element | int | str | bool | None) -> Element: ...

class TreelengthConnected:
    def get_tree_decomposition(self) -> Element: ...
    def get_length(self) -> Element: ...
    def is_less_than_k(self) -> bool: ...
    def treelength(
        self,
        G: Element | int | str | bool | None,
        k: int,
        certificate: Element | int | str | bool | None,
    ) -> Element: ...
