"""Regression for scalar propagation through rational linear algebra (issue 41)."""

from typing import assert_type

from sage.matrix.constructor import matrix
from sage.matrix.matrix import Matrix
from sage.matrix.matrix0 import Matrix as Matrix0
from sage.matrix.matrix_integer_dense import Matrix_integer_dense
from sage.matrix.matrix_rational_dense import Matrix_rational_dense
from sage.matrix.matrix_space import MatrixSpace
from sage.modules.free_module import FreeModule, FreeModule_ambient
from sage.modules.free_module_element import FreeModuleElement, vector
from sage.rings.integer import Integer
from sage.rings.integer_ring import ZZ
from sage.rings.rational import Rational
from sage.rings.rational_field import QQ
from sage.rings.ring import CommutativeRing, Field
from sage.structure.parent import Parent


def parent_contract(field: Field[Rational], ring: CommutativeRing[Rational]) -> None:
    assert_type(field.an_element(), Rational)
    assert_type(ring.an_element(), Rational)


def rational_linear_algebra() -> None:
    parent: Parent[Rational] = QQ
    assert_type(parent.an_element(), Rational)
    a = matrix(QQ, [[1, 2], [3, 4]])
    b = matrix(ZZ, [[1, 0], [0, 1]])
    assert_type(a, Matrix_rational_dense)
    assert_type(b, Matrix_integer_dense)
    assert_type(a * a, Matrix_rational_dense)
    assert_type(a * b, Matrix_rational_dense)
    assert_type(b * a, Matrix_rational_dense)
    v = vector(QQ, [1, 2])
    z = vector(ZZ, [1, 2])
    assert_type(v, FreeModuleElement[Rational])
    assert_type(z, FreeModuleElement[Integer])
    assert_type((a * v).dot_product(v), Rational)
    assert_type((b * z).dot_product(z), Integer)
    assert_type(a.transpose(), Matrix_rational_dense)
    assert_type(a.inverse(), Matrix_rational_dense)
    assert_type(b.change_ring(QQ), Matrix0[Rational])
    assert_type(matrix.identity(QQ, 2), Matrix[Rational])
    assert_type(MatrixSpace(QQ, 2), MatrixSpace[Rational])
    assert_type(FreeModule(QQ, 2), FreeModule_ambient[Rational])
    assert_type(matrix(QQ, {(0, 0): 1}, sparse=True), Matrix[Rational])
