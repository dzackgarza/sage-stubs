from collections.abc import Iterator
from types import EllipsisType

def xsrange(
    start: object,
    end: object | None = ...,
    step: object = ...,
    universe: object | None = ...,
    *,
    coerce: bool = ...,
    include_endpoint: bool = ...,
    endpoint_tolerance: float = ...,
) -> Iterator[object]: ...
def srange(*args: object, **kwds: object) -> list[object]: ...
def ellipsis_iter[T](*args: T | EllipsisType, step: T | None = ...) -> Iterator[T]: ...
def ellipsis_range[T](*args: T | EllipsisType, step: T | None = ...) -> list[T]: ...
