from sage.categories.action import Action
from sage.structure.element import Element
from sage.structure.parent import ElementConstructorInput, Parent

class GenericAction(Action):
    def __init__(
        self, G: Parent, S: Parent | type, is_left: bool, check: bool = True
    ) -> None: ...
    def codomain(self) -> Parent: ...

class ActOnAction(GenericAction):
    def _act_(
        self, g: ElementConstructorInput, x: ElementConstructorInput
    ) -> Element: ...

class ActedUponAction(GenericAction):
    def _act_(
        self, g: ElementConstructorInput, x: ElementConstructorInput
    ) -> Element: ...

def detect_element_action(
    X: Parent,
    Y: Parent | type,
    X_on_left: bool,
    X_el: Element | None = None,
    Y_el: Element | None = None,
) -> Action | None: ...

class ModuleAction(Action):
    def __init__(
        self,
        G: Parent,
        S: Parent | type,
        g: Element | None = None,
        a: Element | None = None,
        check: bool = True,
    ) -> None: ...
    def __reduce__(self) -> tuple[type, tuple[object, ...]]: ...
    def _repr_name_(self) -> str: ...
    def codomain(self) -> Parent: ...
    def domain(self) -> Parent: ...
    def __invert__(self) -> Action: ...

class LeftModuleAction(ModuleAction):
    def _act_(
        self, g: ElementConstructorInput, a: ElementConstructorInput
    ) -> Element: ...

class RightModuleAction(ModuleAction):
    def _act_(
        self, g: ElementConstructorInput, a: ElementConstructorInput
    ) -> Element: ...

class IntegerAction(Action):
    def __init__(
        self, Z: Parent | type, S: Parent | type, is_left: bool, op: object
    ) -> None: ...
    def __reduce__(self) -> tuple[type, tuple[Parent | type, Parent | type, bool]]: ...
    def __invert__(self) -> Action: ...

class IntegerMulAction(IntegerAction):
    def __init__(
        self,
        Z: Parent | type,
        M: Parent | type,
        is_left: bool = True,
        m: Element | None = None,
    ) -> None: ...
    def _act_(
        self, nn: ElementConstructorInput, a: ElementConstructorInput
    ) -> Element: ...
    def _repr_name_(self) -> str: ...

class IntegerPowAction(IntegerAction):
    def __init__(
        self,
        Z: Parent | type,
        M: Parent | type,
        is_left: bool = False,
        m: Element | None = None,
    ) -> None: ...
    def _act_(
        self, n: ElementConstructorInput, a: ElementConstructorInput
    ) -> Element: ...
    def _repr_name_(self) -> str: ...
