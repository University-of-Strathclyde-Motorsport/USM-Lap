"""Common interface for single-run metrics."""

from collections.abc import Callable

import numpy as np

from usmlap.io.filemap import OutingFileMap, SimFileMap
from usmlap.io.parquet import read_parquet
from usmlap.simulation.settings.simulation import SimSettings
from usmlap.solver.solution_channels import SolutionDataFrame

type MetricFunction[*Ts] = Callable[[*Ts], np.float64]
type RunMetricFunction = MetricFunction[SolutionDataFrame, SimSettings]
type SimMetricFunction = MetricFunction[SimFileMap]


def compute_outing_metric(
    outing: OutingFileMap | None, metric: RunMetricFunction
) -> np.float64:
    """Calculate the value of a metric for an outing."""
    if outing is None:
        return np.float64(np.nan)
    settings = SimSettings.from_file(outing.sim.settings_file)
    solution = read_parquet(outing.parquet_file)
    return metric(solution, settings)


def compute_sim_metric(
    sim: SimFileMap, metric: SimMetricFunction
) -> np.float64:
    """Calculate the value of a metric for a simulation."""
    return metric(sim)
