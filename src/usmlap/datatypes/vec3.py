"""A vector with x, y, and z components."""

from collections.abc import Sequence
from dataclasses import dataclass
from enum import Enum, auto
from typing import Literal

import numpy as np
import numpy.typing as npt
from pydantic import GetCoreSchemaHandler
from pydantic_core import CoreSchema, core_schema


class Axis(Enum):
    """An axis in 3D space."""

    X = auto()
    Y = auto()
    Z = auto()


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

    def get_axis(self, axis: Axis) -> float:
        match axis:
            case Axis.X:
                value = self.x
            case Axis.Y:
                value = self.y
            case Axis.Z:
                value = self.z
        return value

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

    def unit(self) -> Vec3:
        if norm := self.norm():
            return self * (1 / norm)
        raise ValueError("No unit vector for vector with no length")

    def dot(self, other: Vec3) -> float:
        return np.dot(self._array, other._array)

    def cross(self, other: Vec3) -> Vec3:
        return Vec3(np.cross(self._array, other._array))

    @classmethod
    def __get_pydantic_core_schema__(
        cls, _source_type: type, _handler: GetCoreSchemaHandler
    ) -> CoreSchema:
        coordinates = core_schema.tuple_schema(
            [
                core_schema.float_schema(),
                core_schema.float_schema(),
                core_schema.float_schema(),
            ],
        )
        from_coordinates = core_schema.no_info_after_validator_function(
            cls, coordinates
        )

        return core_schema.json_or_python_schema(
            json_schema=from_coordinates,
            python_schema=core_schema.union_schema(
                [
                    core_schema.is_instance_schema(cls),
                    from_coordinates,
                ]
            ),
            serialization=core_schema.plain_serializer_function_ser_schema(
                lambda v: v.as_tuple(),
                return_schema=coordinates,
            ),
        )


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

    def centre(self) -> Vec3:
        return (self.start + self.end) * 0.5
