from collections.abc import Sequence
from types import TracebackType

from sage.structure.category_object import NameSpec
from sage.structure.parent import Parent

class localvars:
    def __init__(
        self,
        obj: Parent,
        names: NameSpec,
        latex_names: Sequence[str] | None = None,
        normalize: bool = True,
    ) -> None: ...
    def __enter__(self) -> None: ...
    def __exit__(
        self,
        type: type[BaseException] | None,
        value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None: ...
