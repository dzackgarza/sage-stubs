from collections.abc import Callable
from types import NotImplementedType
from typing import overload

class AbstractMethod[**P, R]:
    _f: Callable[P, R]
    def __init__(self, f: Callable[P, R], optional: bool = False) -> None: ...
    def __call__(self, *args: P.args, **kwds: P.kwargs) -> R: ...
    def __repr__(self) -> str: ...
    def _sage_src_lines_(self) -> tuple[list[str], int]: ...
    def __get__(
        self, instance: object, cls: type
    ) -> AbstractMethod[P, R] | NotImplementedType: ...
    def is_optional(self) -> bool: ...

@overload
def abstract_method[**P, R](
    func: None = None,
    /,
    *,
    optional: bool = False,
) -> Callable[[Callable[P, R]], Callable[P, R]]: ...
@overload
def abstract_method[**P, R](
    func: Callable[P, R],
    /,
    *,
    optional: bool = False,
) -> Callable[P, R]: ...
def abstract_methods_of_class[Class](cls: type[Class]) -> dict[str, list[str]]: ...
