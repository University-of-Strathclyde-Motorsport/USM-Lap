"""Settings for an outing."""

from usmlap.core.serialisable import Serialisable
from usmlap.track.settings import TrackSettings


class OutingSettings(Serialisable):
    """Settings for an outing."""

    id: str
    track: TrackSettings
