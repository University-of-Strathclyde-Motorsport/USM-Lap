"""Settings for a single simulation."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

from pydantic import (
    AfterValidator,
    BeforeValidator,
    Field,
    PlainSerializer,
    computed_field,
)

from usmlap.core.filepath import OUTPUT_ROOT
from usmlap.core.git_tools import get_git_hash
from usmlap.core.serialisable import Serialisable
from usmlap.model.context import GlobalContext
from usmlap.plot.generate_plots import PlotSettings
from usmlap.simulation.settings.boundary_conditions import (
    BoundaryConditionSettings,
)
from usmlap.simulation.settings.competition import CompetitionData
from usmlap.simulation.settings.outing import OutingSettings
from usmlap.simulation.settings.vehicle import VehicleSettings
from usmlap.solver import QuasiTransientSolver as QT
from usmlap.solver import SolverInterface, SolverRegistry
from usmlap.vehicle.vehicle import Vehicle


class SimSettings(Serialisable):
    """Settings for a single simulation."""

    sim_name: str = ""
    plot_colour: str | None = None
    solver: Annotated[
        type[SolverInterface],
        BeforeValidator(SolverRegistry.get_or_raise),
        PlainSerializer(SolverRegistry.get_key, return_type=str),
    ] = QT
    outings: Annotated[
        list[OutingSettings], AfterValidator(_ensure_at_least_one_outing)
    ]
    output_path: Path = OUTPUT_ROOT
    vehicle: VehicleSettings
    boundary_conditions: BoundaryConditionSettings
    competition_data: CompetitionData = Field(
        default_factory=CompetitionData.default
    )
    plots: PlotSettings = Field(default_factory=PlotSettings)

    @computed_field
    def git_version(self) -> str:
        return get_git_hash()

    def get_global_context(self, vehicle: Vehicle) -> GlobalContext:
        # TODO: remove this
        return GlobalContext(
            environment=self.vehicle.environment,
            lambdas=self.vehicle.lambdas,
            vehicle=vehicle,
        )


def _ensure_at_least_one_outing(
    outings: list[OutingSettings],
) -> list[OutingSettings]:
    """Ensure at least one outing is defined."""
    if len(outings) == 0:
        raise ValueError("At least one outing must be defined")
    return outings
