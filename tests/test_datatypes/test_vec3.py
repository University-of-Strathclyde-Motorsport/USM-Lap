"""Unit tests for the ``usmlap.datatypes.vec3`` module."""

import pytest

from usmlap.datatypes.vec3 import Line, Vec3


@pytest.fixture
def vec() -> Vec3:
    return Vec3([3, 4, 5])


@pytest.fixture
def origin() -> Vec3:
    return Vec3([0, 0, 0])


def test_invalid_length_raises_error():
    with pytest.raises(ValueError):
        Vec3([0, 1])


def test_components(vec: Vec3):
    assert vec.x == 3
    assert vec.y == 4
    assert vec.z == 5


def test_as_tuple(vec: Vec3):
    assert vec.as_tuple() == (3, 4, 5)


def test_flip(vec: Vec3):
    assert vec.flip_x().as_tuple() == (-3, 4, 5)
    assert vec.flip_y().as_tuple() == (3, -4, 5)
    assert vec.flip_z().as_tuple() == (3, 4, -5)


def test_eq(vec: Vec3):
    assert vec == vec  # noqa: S5863, PLR0124


def test_negate(vec: Vec3):
    assert (-vec).as_tuple() == (-3, -4, -5)


def test_add(vec: Vec3):
    assert (vec + 1).as_tuple() == (4, 5, 6)
    assert (vec + vec).as_tuple() == (6, 8, 10)


def test_sub(vec: Vec3):
    assert (vec - 1).as_tuple() == (2, 3, 4)
    assert (vec - vec).as_tuple() == (0, 0, 0)


def test_mul(vec: Vec3):
    assert (vec * 2).as_tuple() == (6, 8, 10)
    assert vec * -1 == -vec


def test_norm(vec: Vec3):
    assert vec.norm() == pytest.approx(7.07106781186548)


def test_line(vec: Vec3, origin: Vec3):
    line = Line(start=origin, end=vec)
    assert line.delta == vec
    assert line.length() == vec.norm()
