"""Create plots of suspension geometry."""

from enum import Enum, auto

import matplotlib.pyplot as plt
from matplotlib.figure import Figure

from usmlap.datatypes.vec3 import Axis
from usmlap.kinematics.points.link import SuspensionLink
from usmlap.kinematics.points.point import Side


class SuspensionLineType(Enum):
    """Line types for suspension geometry plots."""

    WISHBONE = auto()
    PUSHROD = auto()
    TRACKROD = auto()
    UPRIGHT = auto()
    WHEEL_RADIUS = auto()
    ROCKER = auto()
    HEAVE_UNIT = auto()
    ROLL_UNIT = auto()
    POTENTIOMETER = auto()

    def line_colour(self) -> str:
        """Get the colour for a suspension line type."""
        match self:
            case SuspensionLineType.WISHBONE:
                colour = "blue"
            case SuspensionLineType.PUSHROD:
                colour = "red"
            case SuspensionLineType.TRACKROD:
                colour = "green"
            case SuspensionLineType.UPRIGHT:
                colour = "purple"
            case SuspensionLineType.WHEEL_RADIUS:
                colour = "black"
            case SuspensionLineType.ROCKER:
                colour = "magenta"
            case SuspensionLineType.HEAVE_UNIT:
                colour = "darkgreen"
            case SuspensionLineType.ROLL_UNIT:
                colour = "orange"
            case SuspensionLineType.POTENTIOMETER:
                colour = "pink"
        return colour


type SuspensionLines = dict[SuspensionLineType, list[SuspensionLink]]


def plot_suspension_lines(lines: SuspensionLines) -> Figure:
    """Plot a set of suspension lines in 2D and isometric views."""
    fig, axs = plt.subplots(
        nrows=2,
        ncols=2,
        width_ratios=[2, 1],
        height_ratios=[1, 2],
        layout="constrained",
    )
    iso_solt = axs[0, 1].get_subplotspec()
    axs[0, 1].remove()
    axs[0, 1] = fig.add_subplot(iso_solt, projection="3d")
    axs[0, 1].view_init(elev=20, azim=-45)

    for ax in axs.flat:
        ax.grid(True)
        ax.set_aspect("equal")

    plot_suspension_projected(axs[0, 0], lines, (Axis.Y, Axis.X), Side.LEFT)
    plot_suspension_projected(axs[1, 0], lines, (Axis.Y, Axis.Z), Side.LEFT)
    plot_suspension_projected(axs[1, 1], lines, (Axis.X, Axis.Z), Side.LEFT)
    plot_suspension_isometric(axs[0, 1], lines, Side.LEFT)
    plot_suspension_isometric(axs[0, 1], lines, Side.RIGHT)
    _configure_isometric_axes(axs[0, 1])

    return fig


def plot_suspension_projected(
    ax: plt.Axes, lines: SuspensionLines, axes: tuple[Axis, Axis], side: Side
) -> None:
    """Plot a list of suspension lines projected onto a plane."""
    x_axis, y_axis = axes
    for line_type, links in lines.items():
        for link in links:
            line = link.line(side)
            x = [line.start.get_axis(x_axis), line.end.get_axis(x_axis)]
            y = [line.start.get_axis(y_axis), line.end.get_axis(y_axis)]
            ax.plot(x, y, color=line_type.line_colour(), marker="o")
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)


def plot_suspension_isometric(
    ax: plt.Axes, lines: SuspensionLines, side: Side
) -> None:
    """Plot a list of suspension lines in isometric view."""
    for line_type, links in lines.items():
        for link in links:
            line = link.line(side)
            x = [line.start.get_axis(Axis.X), line.end.get_axis(Axis.X)]
            y = [line.start.get_axis(Axis.Y), line.end.get_axis(Axis.Y)]
            z = [line.start.get_axis(Axis.Z), line.end.get_axis(Axis.Z)]
            ax.plot(x, y, z, color=line_type.line_colour(), marker=".")


def _configure_isometric_axes(ax: plt.Axes) -> None:
    """Configure the axes for isometric view."""
    ax.set_axis_off()
    ax.view_init(elev=-30, azim=45)  # ty: ignore
    ax.set_proj_type("ortho")  # ty: ignore
    ax.set_aspect("equal")
    zoom = 0.7  # Smaller means more zoom
    for get_limits, set_limits in (
        (ax.get_xlim3d, ax.set_xlim3d),  # ty: ignore
        (ax.get_ylim3d, ax.set_ylim3d),  # ty: ignore
        (ax.get_zlim3d, ax.set_zlim3d),  # ty: ignore
    ):
        low, high = get_limits()
        center = (low + high) / 2
        half_range = (high - low) * zoom / 2
        set_limits(center - half_range, center + half_range)
