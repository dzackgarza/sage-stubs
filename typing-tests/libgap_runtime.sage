"""Exercise the libgap value/function/procedure distinction in actual Sage."""
from sage.libs.gap.element import GapElement_Function, GapElement_MethodProxy
from sage.libs.gap.libgap import libgap

free = libgap.FreeGroup(2)
permutation = libgap.PermList([2, 1])
group = libgap.Group([permutation])
generators = free.GeneratorsOfGroup()
homomorphism = libgap.GroupHomomorphismByImages(
    free, group, generators, [permutation, permutation]
)
assert homomorphism != libgap.fail
assert isinstance(libgap.FreeGroup, GapElement_Function)
assert isinstance(free.GeneratorsOfGroup, GapElement_MethodProxy)

values = libgap([1, 2])
assert libgap.Add(values, 3) is None
assert values.Add(4) is None
assert libgap.Append(values, [5, 6]) is None
assert values.Append([7]) is None
assert values.sage() == [1, 2, 3, 4, 5, 6, 7]
assert libgap.function_factory("Add")(values, 8) is None
assert values.sage() == [1, 2, 3, 4, 5, 6, 7, 8]
assert not callable(libgap.GlobalRandomSource)
assert not callable(libgap(7))

print("libgap native value/function/procedure contract passed")
