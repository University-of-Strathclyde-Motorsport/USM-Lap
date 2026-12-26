"""Configuration options for line plots."""

from typing import Annotated

from pydantic import BeforeValidator, PlainSerializer

from usmlap.core.colour import HexColour
from usmlap.core.nested_dict import KeyPath, format_keypath, parse_keypath
from usmlap.core.serialisable import Serialisable
from usmlap.post.metrics import RunMetric, RunMetricRegistry
from usmlap.post.metrics.interface import RunMetricFunction


class LineConfig(Serialisable):
    """Configuration options for a line plot."""

    title: str | None = None
    colour: HexColour = HexColour("#003366")
    x_value: Annotated[
        KeyPath,
        BeforeValidator(parse_keypath),
        PlainSerializer(format_keypath),
    ]
    metric: RunMetric
    x_label: str | None = None
    y_label: str | None = None

    @property
    def metric_function(self) -> RunMetricFunction:
        return RunMetricRegistry.get_or_raise(self.metric)
