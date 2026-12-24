from collections.abc import Iterator
from typing import assert_type

from sage.arith.srange import ellipsis_iter, ellipsis_range
from sage.rings.integer import Integer
from sage.rings.rational import Rational


def check_integer_range(start: Integer, end: Integer) -> None:
    assert_type(ellipsis_range(start, Ellipsis, end), list[Integer])
    assert_type(ellipsis_range(start, end, Ellipsis, end, step=start), list[Integer])
    assert_type(ellipsis_iter(start, Ellipsis), Iterator[Integer])


def check_rational_range(start: Rational, end: Rational) -> None:
    assert_type(ellipsis_range(start, Ellipsis, end), list[Rational])
    assert_type(ellipsis_iter(start, Ellipsis, end), Iterator[Rational])


def check_python_range() -> None:
    assert_type(ellipsis_range(1, Ellipsis, 10), list[int])


def check_square_numbers(start: Integer, end: Integer) -> None:
    squares = [n * n for n in ellipsis_range(start, Ellipsis, end)]
    assert_type(squares, list[Integer])
