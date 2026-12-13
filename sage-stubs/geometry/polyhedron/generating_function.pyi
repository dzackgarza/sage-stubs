from sage.structure.element import Element

def generating_function_of_integral_points(
    polyhedron: Element | int | str | bool | None,
    split: Element | int | str | bool | None,
    result_as_tuple: Element | int | str | bool | None,
    name: str,
    names: str,
) -> Element: ...

class _TransformHrepresentation:
    def _transform_(self) -> Element: ...
    def apply_rules(
        self,
        numerator: Element | int | str | bool | None,
        terms: Element | int | str | bool | None,
    ) -> Element: ...

class _SplitOffSimpleInequalities(_TransformHrepresentation): ...

class _EliminateByEquations(_TransformHrepresentation):
    def prepare_equations_transformation(self) -> Element: ...

class _TransformMod(_TransformHrepresentation):
    def generate_mods(self) -> Element: ...
