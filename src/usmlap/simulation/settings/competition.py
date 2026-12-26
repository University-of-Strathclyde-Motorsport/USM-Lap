"""Settings for points calculation."""

from usmlap.core.filepath import LIBRARY_ROOT
from usmlap.core.serialisable import Serialisable


class CompetitionData(Serialisable):
    """Data from a Formula Student competition."""

    print_name: str
    acceleration: AccelerationData
    skidpad: SkidpadData
    autocross: AutocrossData
    efficiency: EfficiencyData
    endurance: EnduranceData

    @staticmethod
    def default() -> CompetitionData:
        default_file = LIBRARY_ROOT / "competition_new" / "FSG_2012.yaml"
        return CompetitionData.from_file(default_file)


class AccelerationData(Serialisable):
    """Data for calculating acceleration points."""

    best_time: float
    minimum_points: float
    maximum_points: float
    maximum_time_scalar: float


class SkidpadData(Serialisable):
    """Data for calculating skidpad points."""

    best_time: float
    minimum_points: float
    maximum_points: float
    maximum_time_scalar: float


class AutocrossData(Serialisable):
    """Data for calculating autocross points."""

    best_time: float
    minimum_points: float
    maximum_points: float
    maximum_time_scalar: float


class EnduranceData(Serialisable):
    """Data for calculating endurance points."""

    best_time: float
    minimum_points: float
    maximum_points: float
    maximum_time_scalar: float


class EfficiencyData(Serialisable):
    """Data for calculating efficiency points."""

    best_ef: float
    minimum_points: float
    maximum_points: float
    maximum_ef_scalar: float
