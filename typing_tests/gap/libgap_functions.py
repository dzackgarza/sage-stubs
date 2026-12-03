from typing import assert_type

from sage.combinat.permutation import Permutation
from sage.groups.perm_gps.permgroup import PermutationGroup_generic
from sage.groups.perm_gps.permgroup_element import PermutationGroupElement
from sage.libs.gap.element import (
    GapElement,
    GapElement_Boolean,
    GapElement_Function,
    GapElement_Integer,
    GapElement_List,
    GapElement_MethodProxy,
    GapElement_Permutation,
    GapElement_Record,
    GapSageValue,
)
from sage.libs.gap.libgap import libgap
from sage.matrix.matrix import Matrix
from sage.modules.free_module_element import FreeModuleElement
from sage.rings.integer import Integer
from sage.rings.integer_ring import ZZ
from sage.structure.element import RingElement


def check_libgap_group_operations() -> None:
    assert_type(libgap.FreeGroup, GapElement_Function[GapElement])
    free = assert_type(libgap.FreeGroup(2), GapElement)
    permutation = libgap.PermList([2, 1])
    group = assert_type(libgap.Group([permutation]), GapElement)
    generators = assert_type(free.GeneratorsOfGroup(), GapElement_List)
    homomorphism = libgap.GroupHomomorphismByImages(
        free, group, generators, [permutation, permutation]
    )
    assert_type(homomorphism, GapElement)
    assert_type(free.GeneratorsOfGroup, GapElement_MethodProxy[GapElement_List])
    # The native Cython list uses __getitem__, not an explicit __iter__.
    assert_type(generators[0], GapElement)
    cosets = libgap.DoubleCosets(group, group, group)
    assert_type(cosets[0].Representative(), GapElement)
    assert_type(libgap.fail, GapElement_Boolean)
    assert_type(libgap([1, 2]), GapElement)


def check_dynamic_function_and_procedure() -> None:
    function = assert_type(libgap.function_factory("Sum"), GapElement_Function)
    assert_type(function([1, 2]), GapElement | None)
    procedure = libgap.function_factory("Add")
    assert_type(procedure(libgap([]), 3), GapElement | None)
    assert_type(libgap.GlobalRandomSource, GapElement)

    # GAP Reference Manual 21.4-2 and 21.4-5: neither procedure returns a value.
    values = libgap([1, 2])
    assert_type(libgap.Add, GapElement_Function[None])
    assert_type(libgap.Append, GapElement_Function[None])
    assert_type(values.Add, GapElement_MethodProxy[None])
    assert_type(values.Append, GapElement_MethodProxy[None])
    values.Add(3)
    libgap.Append(values, [4, 5])


def check_lll_gram_record() -> None:
    result = assert_type(libgap.LLLReducedGramMat([[2, 1], [1, 2]]), GapElement_Record)
    assert_type(result["transformation"], GapElement)
    assert_type(result["remainder"], GapElement)
    assert_type(result.sage(), dict[str, GapSageValue])
    for key, value in result:
        assert_type(key, str)
        assert_type(value, GapElement)


def check_list_and_integer_conversion(
    entry: GapElement_Integer, values: GapElement_List
) -> None:
    assert_type(entry.sage(), Integer)
    assert_type(entry.sage(ZZ), Integer)
    assert_type(entry.sage(int), int)
    assert_type(entry.is_C_int(), bool)
    assert_type(values.matrix(), Matrix[RingElement])
    assert_type(values.matrix(ZZ), Matrix[Integer])
    assert_type(values.vector(), FreeModuleElement[RingElement])
    assert_type(values.vector(ZZ), FreeModuleElement[Integer])
    # iter() supports the real Python sequence protocol, without a fabricated __iter__.
    assert_type(next(iter(values)), GapElement)


def check_permutation_conversion(parent: PermutationGroup_generic) -> None:
    value = assert_type(
        libgap.PermList([2, 1]), GapElement_Permutation | GapElement_Boolean
    )
    if isinstance(value, GapElement_Permutation):
        assert_type(value.sage(), Permutation)
        assert_type(value.sage(parent), PermutationGroupElement)
        assert_type(libgap.ListPerm(value), GapElement_List)


def check_group_actions_and_small_generators() -> None:
    permutation = libgap.PermList([2, 3, 1])
    if isinstance(permutation, GapElement_Permutation):
        group = libgap.Group([permutation])
        assert_type(libgap.SmallGeneratingSet(group), GapElement_List)
        assert_type(libgap.OnPoints(1, permutation), GapElement)
        assert_type(libgap.OnRight(permutation, permutation), GapElement)
        assert_type(libgap.OnSets([1, 3], permutation), GapElement_List)
        assert_type(libgap.OnTuples([1, 3], permutation), GapElement_List)
        assert_type(libgap.OnTuplesSets([[1, 3]], permutation), GapElement_List)
        assert_type(libgap.Orbit(group, [1, 3], libgap.OnSets), GapElement_List)


def check_finite_group_presentation() -> None:
    permutation = libgap.PermList([2, 1])
    if isinstance(permutation, GapElement_Permutation):
        group = libgap.Group([permutation])
        isomorphism = group.IsomorphismFpGroupByGenerators([permutation])
        fp_group = assert_type(isomorphism.Range(), GapElement)
        relators = assert_type(fp_group.RelatorsOfFpGroup(), GapElement_List)
        for relator in iter(relators):
            letters = assert_type(relator.LetterRepAssocWord(), GapElement_List)
            assert_type(next(iter(letters)), GapElement)
