from typing import assert_type

from sage.libs.gap.element import (
    GapElement,
    GapElement_Boolean,
    GapElement_Function,
    GapElement_List,
    GapElement_MethodProxy,
)
from sage.libs.gap.libgap import libgap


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
