"""A suspension member connecting two points."""

from abc import ABC, abstractmethod
from dataclasses import dataclass

from usmlap.datatypes.vec3 import Line
from usmlap.kinematics.components.spring import Spring
from usmlap.kinematics.points.point import Side, SuspensionPoint


class SuspensionLink(ABC):
    """A connection between two suspension points."""

    @abstractmethod
    def line(self, side: Side) -> Line: ...

    @abstractmethod
    def side_line(self, side: Side) -> Line: ...

    def length(self, side: Side) -> float:
        return self.line(side).length()


@dataclass
class SideLink(SuspensionLink):
    """A link between two different points on one side of the car."""

    start: SuspensionPoint
    end: SuspensionPoint

    def line(self, side: Side) -> Line:
        return Line(self.start.get_side(side), self.end.get_side(side))

    def side_line(self, side: Side) -> Line:
        return self.line(side)


@dataclass
class AcrossLink(SuspensionLink):
    """A link between the same point on the left and right hand side."""

    point: SuspensionPoint

    def line(self, side: Side) -> Line:
        return Line(self.point.left, self.point.right)

    def side_line(self, side: Side) -> Line:
        return Line(self.point.get_side(side), self.line(side).centre())


@dataclass
class SuspensionMember:
    """A suspension member connecting two points."""

    link: SuspensionLink


@dataclass
class VirtualLink:
    """A virtual connection between two points."""

    link: SuspensionLink


@dataclass
class Shock:
    """A suspension spring."""

    link: SuspensionLink
    spring: Spring
