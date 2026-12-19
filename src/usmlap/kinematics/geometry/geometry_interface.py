"""An interface for suspension geometries."""

from abc import ABC, abstractmethod
from typing import Self

from matplotlib.figure import Figure

from usmlap.core.datatypes import LeftRight
from usmlap.core.serialisable import Serialisable
from usmlap.kinematics.plot.geometry import (
    SuspensionLines,
    plot_suspension_lines,
)
from usmlap.kinematics.points.link import AcrossLink


class SuspensionGeometry(ABC, Serialisable):
    """Abstract base class for suspension geometries."""

    @property
    @abstractmethod
    def track(self) -> AcrossLink: ...

    @abstractmethod
    def get_suspension_lines(self) -> SuspensionLines: ...

    def plot_suspension(self) -> Figure:
        """Plot the suspension geometry."""
        lines = self.get_suspension_lines()
        return plot_suspension_lines(lines)

    @abstractmethod
    def move_suspension(self, distance: LeftRight[float]) -> Self:
        """Move the suspension to a new position.

        Args:
            distance (float): The distance to move the lower wishbone outboard
                point, with positive values representing an upwards shift.
                The position of the remaining suspension points will be derived.
        """
