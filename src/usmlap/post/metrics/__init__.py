"""Single-run performance metrics."""

from typing import Literal

from usmlap.core.registry import Registry
from usmlap.post.metrics.elapsed_time import calculate_elapsed_time
from usmlap.post.metrics.interface import RunMetricFunction

type RunMetric = Literal["elapsed-time"]

RunMetricRegistry = Registry[RunMetric, RunMetricFunction](name="run metric")
RunMetricRegistry.register("elapsed-time", calculate_elapsed_time)
