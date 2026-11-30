"""Generate line plots across multiple sims in a study."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.figure import Figure

from usmlap.core.nested_dict import get_nested_value
from usmlap.io.filemap import OutingFileMap, StudyFileMap
from usmlap.io.parquet import read_parquet
from usmlap.plot.config.line import LineConfig
from usmlap.simulation.settings import SimSettings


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
    laptime = [_get_laptime(outing) for outing in outings]  # TODO

    ax.plot(x_values, laptime, color=config.colour, marker="o")

    if config.x_label is not None:
        ax.set_xlabel(config.x_label)

    if config.y_label is not None:
        ax.set_ylabel(config.y_label)

    if config.title is not None:
        ax.set_title(config.title)

    ax.grid(True)
    return fig


# TODO: create metrics registry
def _get_laptime(outing: OutingFileMap | None) -> np.float64:
    """Get the laptime for an outing."""
    if outing is None:
        return np.float64(np.nan)
    solution = read_parquet(outing.parquet_file)
    return solution.get_laptime()
