"""Points calculation for Formula Student competitions."""

from collections.abc import Generator

import numpy as np

from usmlap.io.filemap import SimFileMap
from usmlap.io.parquet import read_parquet
from usmlap.post.metrics.elapsed_time import calculate_elapsed_time
from usmlap.post.metrics.interface import RunMetricFunction
from usmlap.simulation.settings.simulation import SimSettings
from usmlap.solver.solution_channels import SolutionDataFrame


def _calculate_points(
    x_team: float,
    x_best: float,
    x_max_scalar: float,
    minimum_points: float,
    maximum_points: float,
) -> np.float64:
    """Calculate the points scored for an event."""
    x_min = min(x_team, x_best)
    x_max = x_min * x_max_scalar

    if x_team >= x_max:
        points = minimum_points
    else:
        scalar = ((x_max - x_team) / (x_max - x_min)) ** 2
        points = minimum_points + scalar * (maximum_points - minimum_points)

    return np.float64(points)


def calculate_acceleration_points(
    solution: SolutionDataFrame, settings: SimSettings
) -> np.float64:
    """Calculate points scored in the acceleration event."""
    data = settings.competition_data.acceleration
    x_team = calculate_elapsed_time(solution, settings)
    return _calculate_points(
        x_team=x_team,
        x_best=data.best_time,
        x_max_scalar=data.maximum_time_scalar,
        minimum_points=data.maximum_points,
        maximum_points=data.maximum_points,
    )


def calculate_skidpad_points(
    solution: SolutionDataFrame, settings: SimSettings
) -> np.float64:
    """Calculate points scored in the skidpad event."""
    data = settings.competition_data.skidpad
    x_team = calculate_elapsed_time(solution, settings) / 2  # Average of L + R
    return _calculate_points(
        x_team=x_team,
        x_best=data.best_time,
        x_max_scalar=data.maximum_time_scalar,
        minimum_points=data.maximum_points,
        maximum_points=data.maximum_points,
    )


def calculate_autocross_points(
    solution: SolutionDataFrame, settings: SimSettings
) -> np.float64:
    """Calculate points scored in the autocross event."""
    data = settings.competition_data.autocross
    x_team = calculate_elapsed_time(solution, settings)
    return _calculate_points(
        x_team=x_team,
        x_best=data.best_time,
        x_max_scalar=data.maximum_time_scalar,
        minimum_points=data.maximum_points,
        maximum_points=data.maximum_points,
    )


def calculate_endurance_points(
    solution: SolutionDataFrame, settings: SimSettings
) -> np.float64:
    """Calculate points scored in the endurance event."""
    data = settings.competition_data.endurance
    x_team = calculate_elapsed_time(solution, settings)
    return _calculate_points(
        x_team=x_team,
        x_best=data.best_time,
        x_max_scalar=data.maximum_time_scalar,
        minimum_points=data.maximum_points,
        maximum_points=data.maximum_points,
    )


def calculate_efficiency_points(
    solution: SolutionDataFrame, settings: SimSettings
) -> np.float64:
    """Calculate points scored in the efficiency event."""
    data = settings.competition_data.efficiency
    x_team = calculate_elapsed_time(solution, settings)
    return _calculate_points(
        x_team=x_team,
        x_best=data.best_ef,
        x_max_scalar=data.maximum_ef_scalar,
        minimum_points=data.maximum_points,
        maximum_points=data.maximum_points,
    )


_OUTING_FOR_POINTS_FUNCTION: dict[RunMetricFunction, str] = {
    calculate_acceleration_points: "acceleration",
    calculate_skidpad_points: "skidpad",
    calculate_autocross_points: "autocross",
    calculate_endurance_points: "endurance",
    calculate_efficiency_points: "endurance",
}


def _calculate_event_points(sim: SimFileMap) -> Generator[np.float64]:
    """Calculate the points scored at each event."""
    settings = SimSettings.from_file(sim.settings_file)
    for metric_fcn, outing_id in _OUTING_FOR_POINTS_FUNCTION.items():
        outing = sim.get_outing(outing_id)
        if outing is None:
            continue
        solution = read_parquet(outing.parquet_file)
        yield metric_fcn(solution, settings)


def calculate_competition_points(sim: SimFileMap) -> np.float64:
    """Calculate the points scored across all events at a competition."""
    return np.float64(sum(_calculate_event_points(sim)))
