"""An interface for suspension geometries."""

from abc import ABC, abstractmethod

from matplotlib.figure import Figure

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
