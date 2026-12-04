"""Metrics for evaluating suspension design."""

from collections.abc import Callable

from usmlap.core.registry import Registry
from usmlap.kinematics.geometry.geometry_interface import SuspensionGeometry
from usmlap.kinematics.points.point import Side

type SuspensionMetric = Callable[[SuspensionGeometry, Side], float]

MetricsRegistry = Registry[str, SuspensionMetric]()
MetricsRegistry.register("Track width", lambda x, s: x.track.length(s))
