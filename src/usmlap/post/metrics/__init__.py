"""Single-run performance metrics."""

from typing import Literal

from usmlap.core.registry import Registry
from usmlap.post.metrics.competition import (
    calculate_acceleration_points,
    calculate_autocross_points,
    calculate_competition_points,
    calculate_efficiency_points,
    calculate_endurance_points,
    calculate_skidpad_points,
)
from usmlap.post.metrics.elapsed_time import calculate_elapsed_time
from usmlap.post.metrics.interface import RunMetricFunction, SimMetricFunction

type RunMetric = Literal[
    "elapsed-time",
    "acceleration-points",
    "skidpad-points",
    "autocross-points",
    "endurance-points",
    "efficiency-points",
]

RunMetricRegistry = Registry[RunMetric, RunMetricFunction](name="run metric")
RunMetricRegistry.register("elapsed-time", calculate_elapsed_time)
RunMetricRegistry.register("acceleration-points", calculate_acceleration_points)
RunMetricRegistry.register("skidpad-points", calculate_skidpad_points)
RunMetricRegistry.register("autocross-points", calculate_autocross_points)
RunMetricRegistry.register("endurance-points", calculate_endurance_points)
RunMetricRegistry.register("efficiency-points", calculate_efficiency_points)


type SimMetric = Literal["competition-points"]

SimMetricRegistry = Registry[SimMetric, SimMetricFunction](name="sim metric")
SimMetricRegistry.register("competition-points", calculate_competition_points)
