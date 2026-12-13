from sage.structure.element import Element

def corneil_habib_paul_tedder_algorithm(
    G: Element | int | str | bool | None,
) -> Element: ...

class NodeType(IntEnum): ...

class Node:
    def is_prime(self) -> bool: ...
    def is_series(self) -> bool: ...
    def is_empty(self) -> bool: ...
    def is_leaf(self) -> bool: ...
    def create_leaf(
        self, cls: Element | int | str | bool | None, v: Element
    ) -> Element: ...
    def print_md_tree(self, root: Element | int | str | bool | None) -> Element: ...
    def recursive_print_md_tree(
        self,
        root: Element | int | str | bool | None,
        level: Element | int | str | bool | None,
    ) -> Element: ...
    def gamma_classes(self, graph: Element | int | str | bool | None) -> Element: ...
    def habib_maurer_algorithm(
        self,
        graph: Element | int | str | bool | None,
        g_classes: Element | int | str | bool | None,
    ) -> Element: ...
    def modular_decomposition(
        self, G: Element | int | str | bool | None, algorithm: str
    ) -> Element: ...
    def check_modular_decomposition(
        self,
        tree_root: Element | int | str | bool | None,
        graph: Element | int | str | bool | None,
    ) -> Element: ...
    def check_maximal_modules(
        self,
        tree_root: Element | int | str | bool | None,
        graph: Element | int | str | bool | None,
    ) -> Element: ...
    def get_vertices(
        self, component_root: Element | int | str | bool | None
    ) -> Element: ...
    def recurse_component(
        self,
        node: Element | int | str | bool | None,
        vertices: Element | int | str | bool | None,
    ) -> Element: ...
    def get_module_type(self, graph: Element | int | str | bool | None) -> Element: ...
    def form_module(
        self,
        index: int,
        other_index: Element | int | str | bool | None,
        tree_root: Element | int | str | bool | None,
        graph: Element | int | str | bool | None,
    ) -> Element: ...
    def check_module(
        self,
        module: Element | int | str | bool | None,
        graph: Element | int | str | bool | None,
    ) -> Element: ...
    def children_node_type(
        self,
        module: Element | int | str | bool | None,
        node_type: Element | int | str | bool | None,
    ) -> Element: ...
    def either_connected_or_not_connected(
        self,
        v: Element,
        vertices_in_module: Element | int | str | bool | None,
        graph: Element | int | str | bool | None,
    ) -> Element: ...
    def tree_to_nested_tuple(
        self, root: Element | int | str | bool | None
    ) -> Element: ...
    def nested_tuple_to_tree(
        self, nest: Element | int | str | bool | None
    ) -> Element: ...
    def equivalent_trees(
        self,
        root1: Element | int | str | bool | None,
        root2: Element | int | str | bool | None,
    ) -> Element: ...
    def node_id(self, root: Element | int | str | bool | None) -> Element: ...
    def relabel_tree(
        self,
        root: Element | int | str | bool | None,
        perm: Element | int | str | bool | None,
    ) -> Element: ...
    def check_gamma_modules(
        self,
        trials: Element | int | str | bool | None,
        vertices: Element | int | str | bool | None,
        prob: Element | int | str | bool | None,
        verbose: bool,
    ) -> Element: ...
    def permute_decomposition(
        self,
        trials: Element | int | str | bool | None,
        algorithm: str,
        vertices: Element | int | str | bool | None,
        prob: Element | int | str | bool | None,
        verbose: bool,
    ) -> Element: ...
    def random_md_tree(
        self,
        max_depth: Element | int | str | bool | None,
        max_fan_out: Element | int | str | bool | None,
        leaf_probability: Element | int | str | bool | None,
    ) -> Element: ...
    def rand_md_tree(
        self,
        max_depth: Element | int | str | bool | None,
        parent_type: Element | int | str | bool | None,
    ) -> Element: ...
    def md_tree_to_graph(
        self,
        root: Element | int | str | bool | None,
        prime_node_generator: Element | int | str | bool | None,
    ) -> Element: ...
    def tree_to_vertices_and_edges(
        self, root: Element | int | str | bool | None
    ) -> Element: ...
    def check_algos_are_equivalent(
        self,
        trials: Element | int | str | bool | None,
        graph_gen: Element | int | str | bool | None,
        verbose: bool,
    ) -> Element: ...

class IntEnum: ...
