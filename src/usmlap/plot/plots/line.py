"""Generate line plots across multiple sims in a study."""

import matplotlib.pyplot as plt
from matplotlib.figure import Figure

from usmlap.core.nested_dict import get_nested_value
from usmlap.io.filemap import StudyFileMap
from usmlap.plot.config.line import LineConfig
from usmlap.post.metrics.interface import compute_outing_metric
from usmlap.simulation.settings.simulation import SimSettings


def plot_line(study: StudyFileMap, outing: str, config: LineConfig) -> Figure:
    """Create a line plot."""
    fig, ax = plt.subplots(layout="constrained")

    sim_settings = [
        SimSettings.from_file(sim.settings_file).as_dict() for sim in study.sims
    ]
    x_values = [
        get_nested_value(settings, config.x_value, float)
        for settings in sim_settings
    ]

    outings = [sim.get_outing(outing) for sim in study.sims]
    y_values = [
        compute_outing_metric(outing, config.metric_function)
        for outing in outings
    ]

    ax.plot(x_values, y_values, color=config.colour, marker="o")

    if config.x_label is not None:
        ax.set_xlabel(config.x_label)

    if config.y_label is not None:
        ax.set_ylabel(config.y_label)

    if config.title is not None:
        ax.set_title(config.title)

    ax.grid(True)
    return fig
