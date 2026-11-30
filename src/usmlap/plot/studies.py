"""This module plots charts of multiple sweeps in a study."""

from pydantic import Field

from usmlap.core.serialisable import Serialisable


class StudyLineConfig(Serialisable):
    """Configuration options for a study plot."""

    config: str
    outing_id: str


class StudyWaveform(Serialisable):
    """Configuration options for a study waveform."""

    config: str
    outing_id: str


class StudyPlots(Serialisable):
    """A set of plots to generate for a study."""

    line: list[StudyLineConfig] = Field(default_factory=list)
    waveform: list[StudyWaveform] = Field(default_factory=list)
