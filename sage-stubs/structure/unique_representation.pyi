from collections.abc import Callable
from typing import Protocol, Self

from sage.misc.fast_methods import WithEqualityById

class _Classcall[**P](Protocol):
    def __call__[T](self, cls: type[T], *args: P.args, **options: P.kwargs) -> T: ...

type _PickleReduction[T] = (
    tuple[Callable[..., T], tuple[object, ...]]
    | tuple[Callable[..., T], tuple[object, ...], dict[str, object]]
)

class WithPicklingByInitArgs:
    __classcall__: _Classcall[...]
    def __reduce__(self) -> _PickleReduction[Self]: ...
    def __copy__(self) -> Self: ...
    def __deepcopy__(self, memo: dict[int, object]) -> Self: ...
    def __getstate__(self) -> dict[str, object] | tuple[object, ...]: ...
    def __setstate__(self, d: dict[str, object] | tuple[object, ...]) -> None: ...

def unreduce[**P, T](
    cls: Callable[P, T], args: tuple[object, ...], keywords: dict[str, object]
) -> T: ...

class CachedRepresentation(WithPicklingByInitArgs):
    __classcall__: _Classcall[...]
    @classmethod
    def _clear_cache_(cls) -> None: ...

class UniqueRepresentation(WithEqualityById, CachedRepresentation): ...
