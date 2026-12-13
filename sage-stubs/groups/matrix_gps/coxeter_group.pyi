from sage.groups.matrix_gps.finitely_generated import (
    FinitelyGeneratedMatrixGroup_generic,
)
from sage.structure.unique_representation import UniqueRepresentation

class CoxeterMatrixGroup(
    UniqueRepresentation, FinitelyGeneratedMatrixGroup_generic
): ...
