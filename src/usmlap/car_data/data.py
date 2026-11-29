"""Definitions of testing data channels."""

from collections.abc import Iterable
from dataclasses import dataclass

import numpy as np

from usmlap.core.datatypes import Array1D


@dataclass(frozen=True)
class DataChannel:
    """A data channel with a name and associated data."""

    _timestamps: Array1D
    _values: Array1D

    def __post_init__(self) -> None:
        if len(self._timestamps) != len(self._values):
            msg = (
                "Data channel size mismatch: "
                f"{len(self._timestamps)} timestamps "
                f"but {len(self._values)} values"
            )
            raise ValueError(msg)

    @staticmethod
    def from_lists(
        timestamps: Iterable[float], values: Iterable[float]
    ) -> DataChannel:
        """Construct a data channel from two lists of timestamps and values."""
        return DataChannel(
            np.array(timestamps, dtype=np.float64),
            np.array(values, dtype=np.float64),
        )

    @staticmethod
    def from_tuples(data: list[tuple[float, float]]) -> DataChannel:
        """Construct a data channel from a list of (timestamp, value) tuples."""
        if len(data) == 0:
            return DataChannel(np.array([]), np.array([]))

        timestamps, values = zip(*data, strict=True)
        return DataChannel.from_lists(timestamps, values)

    def as_tuples(self) -> list[tuple[float, float]]:
        return list(zip(self._timestamps, self._values, strict=True))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, DataChannel):
            return NotImplemented
        return bool(
            np.all(self._timestamps == other._timestamps)
            and np.all(self._values == other._values)
        )

    def __len__(self) -> int:
        return len(self._timestamps)

    @property
    def start_time(self) -> np.float64:
        if len(self) == 0:
            return np.float64(np.nan)
        return self._timestamps[0]

    @property
    def end_time(self) -> np.float64:
        if len(self) == 0:
            return np.float64(np.nan)
        return self._timestamps[-1]


@dataclass
class CarData:
    """A set of data channels for an event."""

    channels: dict[str, DataChannel]
    start_time: np.float64
    end_time: np.float64

    def __init__(self, channels: dict[str, DataChannel]) -> None:
        """Initialise a TestingData object with a dictionary of channels."""
        self.channels = channels
        self.start_time = np.nanmin(
            [channel.start_time for channel in channels.values()]
        )
        self.end_time = np.nanmax(
            [channel.end_time for channel in channels.values()]
        )

    def __contains__(self, channel: str) -> bool:
        return channel in self.channels

    def list_channels(self) -> list[str]:
        return list(self.channels.keys())

    def get_channel(self, channel_name: str) -> DataChannel | None:
        return self.channels.get(channel_name)
