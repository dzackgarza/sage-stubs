# Generated from the pinned Sage 10.7 source tree.
from sage.libs.gap.context_managers import GlobalVariableContext
from sage.libs.gap.element import (
    GapElement,
    GapElement_Boolean,
    GapElement_Function,
    GapElement_Integer,
    GapElement_List,
    GapElement_Permutation,
    GapElement_Record,
)
from sage.rings.integer import Integer
from sage.structure.parent import Parent

class Gap(Parent[GapElement]):
    # GAP global functions resolved by libgap.pyx:762. The declarations
    # distinguish known functions from other dynamically resolved globals.
    ActionHomomorphism: GapElement_Function[GapElement]
    # GAP Reference Manual §§21.4-2, 21.4-5: side-effect-only list operations.
    Add: GapElement_Function[None]
    Append: GapElement_Function[None]
    Centralizer: GapElement_Function[GapElement]
    DoubleCosets: GapElement_Function[GapElement_List]
    Elements: GapElement_Function[GapElement_List]
    EpimorphismFromFreeGroup: GapElement_Function[GapElement]
    ExtRepOfObj: GapElement_Function[GapElement_List]
    FreeGroup: GapElement_Function[GapElement]
    GeneratorsOfGroup: GapElement_Function[GapElement_List]
    Group: GapElement_Function[GapElement]
    GroupHomomorphismByImages: GapElement_Function[GapElement]
    Image: GapElement_Function[GapElement]
    Int: GapElement_Function[GapElement_Integer | GapElement_Boolean]
    Intersection: GapElement_Function[GapElement]
    IsSubgroup: GapElement_Function[GapElement_Boolean]
    IsSubset: GapElement_Function[GapElement_Boolean]
    ListPerm: GapElement_Function[GapElement_List]
    # GAP Reference Manual §25.5-2: result is a record with remainder,
    # relations, and transformation components.
    LLLReducedGramMat: GapElement_Function[GapElement_Record]
    Normalizer: GapElement_Function[GapElement]
    NullspaceIntMat: GapElement_Function[GapElement_List]
    NullspaceMat: GapElement_Function[GapElement_List]
    OnPoints: GapElement_Function[GapElement]
    OnRight: GapElement_Function[GapElement]
    # GAP Reference Manual §§41.2-4, 41.2-5, 41.2-10: list-valued actions.
    OnSets: GapElement_Function[GapElement_List]
    OnTuples: GapElement_Function[GapElement_List]
    OnTuplesSets: GapElement_Function[GapElement_List]
    One: GapElement_Function[GapElement]
    Orbit: GapElement_Function[GapElement_List]
    Orbits: GapElement_Function[GapElement_List]
    # GAP Reference Manual §42.5-2: invalid image lists return fail.
    PermList: GapElement_Function[GapElement_Permutation | GapElement_Boolean]
    Position: GapElement_Function[GapElement_Integer | GapElement_Boolean]
    PreImage: GapElement_Function[GapElement]
    PreImagesRepresentative: GapElement_Function[GapElement]
    RepresentativeAction: GapElement_Function[GapElement]
    Size: GapElement_Function[GapElement]
    # GAP Reference Manual §39.22-4: a list of generators, not necessarily minimal.
    SmallGeneratingSet: GapElement_Function[GapElement_List]
    Stabilizer: GapElement_Function[GapElement]
    Subgroup: GapElement_Function[GapElement]
    TrivialSubgroup: GapElement_Function[GapElement]
    ZmodnZ: GapElement_Function[GapElement]
    fail: GapElement_Boolean
    # libgap.pyx:479: ``None`` when GAP returns no value.
    def eval(self, gap_command: str) -> GapElement | None: ...
    def load_package(self, pkg: str) -> GapElement: ...
    def function_factory(self, function_name: str) -> GapElement_Function: ...
    def set_global(self, variable: str, value: object) -> None: ...
    def unset_global(self, variable: str) -> None: ...
    def get_global(self, variable: str) -> GapElement: ...
    def global_context(self, variable: str, value: object) -> GlobalVariableContext: ...
    def set_seed(self, seed: int | Integer | None = None) -> int | Integer: ...
    def zero(self) -> GapElement: ...
    def one(self) -> GapElement: ...
    def __init__(self) -> None: ...
    def __repr__(self) -> str: ...
    def __dir__(self) -> list[str]: ...
    def __getattr__(self, name: str) -> GapElement: ...
    # libgap.pyx:796: the object count, ``TotalMemoryAllocated()`` and the
    # ``GasmanStatistics()`` record, converted by ``.sage()``.
    def show(self) -> dict[str, int | Integer | dict[str, list[Integer]]]: ...
    def count_GAP_objects(self) -> int: ...
    def collect(self) -> None: ...

# libgap.pyx:871.
libgap: Gap
