from collections.abc import Iterable

from sage.categories.category import Category
from sage.categories.category_singleton import Category_singleton
from sage.categories.tensor import TensorProductsCategory
from sage.graphs.digraph import DiGraph
from sage.graphs.graph import Graph
from sage.structure.element import Element
from sage.structure.parent import Parent

class RegularCrystals(Category_singleton):
    def super_categories(self) -> list[Category]: ...
    def example(self, n: int = 3) -> Parent: ...
    def additional_structure(self) -> None: ...

    class MorphismMethods:
        def is_isomorphism(self) -> bool: ...

    class ParentMethods:
        def demazure_operator(
            self, element: Element, reduced_word: Iterable[int]
        ) -> Element: ...
        def demazure_subcrystal(
            self,
            element: Element,
            reduced_word: Iterable[int],
            only_support: bool = True,
        ) -> Parent: ...
        def _test_stembridge_local_axioms(
            self,
            index_set: Iterable[int | str] | None = None,
            verbose: bool = False,
            complete: bool = False,
            **options: object,
        ) -> bool: ...
        def dual_equivalence_graph(
            self,
            X: Iterable[Element] | None = None,
            index_set: Iterable[int | str] | None = None,
            directed: bool = True,
        ) -> DiGraph: ...

    class ElementMethods:
        def epsilon(self, i: int | str) -> int: ...
        def phi(self, i: int | str) -> int: ...
        def weight(self) -> Element: ...
        def demazure_operator_simple(
            self, i: int | str, ring: Parent | None = None
        ) -> Element: ...
        def stembridgeDelta_depth(self, i: int | str, j: int | str) -> int: ...
        def stembridgeDelta_rise(self, i: int | str, j: int | str) -> int: ...
        def stembridgeDel_depth(self, i: int | str, j: int | str) -> int: ...
        def stembridgeDel_rise(self, i: int | str, j: int | str) -> int: ...
        def stembridgeTriple(
            self, i: int | str, j: int | str
        ) -> tuple[int, int, int] | None: ...
        def _test_stembridge_local_axioms(
            self,
            index_set: Iterable[int | str] | None = None,
            verbose: bool = False,
            **options: object,
        ) -> bool: ...
        def dual_equivalence_class(
            self, index_set: Iterable[int | str] | None = None
        ) -> Graph: ...

    class TensorProducts(TensorProductsCategory):
        def extra_super_categories(self) -> list[Category]: ...
