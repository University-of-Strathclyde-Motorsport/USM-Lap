"""Mappings for converting car data to parquet data."""

from dataclasses import dataclass
from pathlib import Path

from pydantic import BaseModel, TypeAdapter

from usmlap.core.filepath import CONFIG_ROOT
from usmlap.solver.solution_channels import ChannelId

DEFAULT_CHANNEL_MAP = CONFIG_ROOT / "channel_map.json"


class ChannelConfig(BaseModel):
    """Configuration for a single car data channel."""

    channel: str
    scaling: float = 1


@dataclass
class ChannelMap:
    """A map for converting car data to parquet data."""

    channels: dict[ChannelId, list[ChannelConfig]]


_CHANNEL_MAP_ADAPTER = TypeAdapter(dict[ChannelId, list[ChannelConfig]])


def load_channel_map(filepath: Path) -> ChannelMap:
    """Load a channel map from a file."""
    json_str = filepath.read_text()
    channels = _CHANNEL_MAP_ADAPTER.validate_json(json_str)
    return ChannelMap(channels)
