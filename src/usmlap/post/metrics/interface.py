"""Common interface for single-run metrics."""

from collections.abc import Callable

import numpy as np

from usmlap.io.filemap import OutingFileMap
from usmlap.io.parquet import read_parquet
from usmlap.solver.solution_channels import SolutionDataFrame

type RunMetricFunction = Callable[[SolutionDataFrame], np.float64]


def compute_metric(
    outing: OutingFileMap | None, metric: RunMetricFunction
) -> np.float64:
    """Calculate the value of a metric for an outing."""
    if outing is None:
        return np.float64(np.nan)
    solution = read_parquet(outing.parquet_file)
    return metric(solution)
