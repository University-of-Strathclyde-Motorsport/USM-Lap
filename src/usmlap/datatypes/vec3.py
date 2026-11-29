"""A vector with x, y, and z components."""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal

import numpy as np
import numpy.typing as npt


class Vec3:
    """Represents a vector with x, y, and z components.

    Attributes:
        x (float): x component.
        y (float): y component.
        z (float): z component.
    """

    _array: np.ndarray[tuple[Literal[3]], np.dtype[np.float64]]

    def __init__(
        self, values: Sequence[float] | npt.NDArray[np.float64]
    ) -> None:
        if len(values) != 3:
            raise ValueError("Vec3 must contain 3 values")
        self._array = np.array(values, dtype=np.float64)

    @property
    def x(self) -> float:
        return self._array[0]

    @property
    def y(self) -> float:
        return self._array[1]

    @property
    def z(self) -> float:
        return self._array[2]

    def as_tuple(self) -> tuple[float, float, float]:
        return (self.x, self.y, self.z)

    def flip_x(self) -> Vec3:
        return Vec3((-self.x, self.y, self.z))

    def flip_y(self) -> Vec3:
        return Vec3((self.x, -self.y, self.z))

    def flip_z(self) -> Vec3:
        return Vec3((self.x, self.y, -self.z))

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Vec3):
            return bool(np.all(self._array == other._array))
        return NotImplemented

    def __add__(self, other: Vec3 | float) -> Vec3:
        if isinstance(other, Vec3):
            return Vec3(self._array + other._array)
        elif isinstance(other, float | int):
            return Vec3(self._array + other)
        return NotImplemented

    def __neg__(self) -> Vec3:
        return Vec3(-self._array)

    def __sub__(self, other: Vec3 | float) -> Vec3:
        if isinstance(other, Vec3):
            return Vec3(self._array - other._array)
        elif isinstance(other, float | int):
            return Vec3(self._array - other)
        return NotImplemented

    def __mul__(self, other: float) -> Vec3:
        if isinstance(other, float | int):
            return Vec3(self._array * other)
        return NotImplemented

    def norm(self) -> float:
        return np.sqrt(np.sum(self._array**2))


@dataclass
class Line:
    """A line between two Vec3s."""

    start: Vec3
    end: Vec3

    @property
    def delta(self) -> Vec3:
        return self.end - self.start

    def length(self) -> float:
        return self.delta.norm()
