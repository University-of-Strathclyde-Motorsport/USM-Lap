"""Wrapper types for suspension points to handle asymmetric setups."""

from abc import ABC, abstractmethod
from enum import Enum, auto

from pydantic import BaseModel, Field

from usmlap.datatypes.vec3 import Vec3


class Side(Enum):
    """Enumeration of left and right sides."""

    LEFT = auto()
    RIGHT = auto()


class SuspensionPoint(ABC):
    """Wrapper type for suspension points to handle asymmetric setups."""

    @property
    @abstractmethod
    def left(self) -> Vec3: ...

    @property
    @abstractmethod
    def right(self) -> Vec3: ...

    def get_side(self, side: Side) -> Vec3:
        match side:
            case Side.LEFT:
                point = self.left
            case Side.RIGHT:
                point = self.right
        return point


class Symmetric(SuspensionPoint, BaseModel):
    """A suspension point mirrored about the y-axis."""

    left_value: Vec3 = Field(..., alias="left")

    @property
    def left(self) -> Vec3:
        return self.left_value

    @property
    def right(self) -> Vec3:
        return self.left.flip_y()


class Asymmetric(SuspensionPoint, BaseModel):
    """A suspension point with different positions on the left and right."""

    left_value: Vec3 = Field(..., alias="left")
    right_value: Vec3 = Field(..., alias="right")

    @property
    def left(self) -> Vec3:
        return self.left_value

    @property
    def right(self) -> Vec3:
        return self.right_value
