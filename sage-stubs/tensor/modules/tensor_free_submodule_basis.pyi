from collections.abc import Iterator, Sequence

from sage.rings.integer import Integer
from sage.tensor.modules.free_module_basis import Basis_abstract
from sage.tensor.modules.free_module_tensor import FreeModuleTensor
from sage.tensor.modules.tensor_free_module import TensorFreeModule

type _Index = int | Integer
type _IndexTuple = tuple[_Index, ...]
type _Symbol = str | Sequence[str]
type _Indices = Sequence[str] | None

class TensorFreeSubmoduleBasis_sym(Basis_abstract[_IndexTuple, FreeModuleTensor]):
    def __init__(
        self,
        tensor_module: TensorFreeModule,
        symbol: _Symbol,
        latex_symbol: _Symbol | None = ...,
        indices: _Indices = ...,
        latex_indices: _Indices = ...,
        symbol_dual: _Symbol | None = ...,
        latex_symbol_dual: _Symbol | None = ...,
    ) -> None: ...
    def _repr_(self) -> str: ...
    def keys(self) -> Iterator[_IndexTuple]: ...
    def values(self) -> Iterator[FreeModuleTensor]: ...
    def __getitem__(self, index: int) -> FreeModuleTensor: ...
