"""Elapsed time."""

import numpy as np

from usmlap.simulation.settings.simulation import SimSettings
from usmlap.solver.solution_channels import ChannelId, SolutionDataFrame


def calculate_elapsed_time(
    solution: SolutionDataFrame, _: SimSettings
) -> np.float64:
    """Get the elapsed time for a run."""
    time = solution.get_channel(ChannelId.TIME)
    if np.all(np.isnan(time)):
        return np.float64(np.nan)
    return np.nansum(time)
