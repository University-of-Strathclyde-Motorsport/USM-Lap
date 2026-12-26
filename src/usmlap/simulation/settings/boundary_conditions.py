"""Boundary conditions for the simulation."""

from pydantic import BaseModel, Field


class BoundaryConditionSettings(BaseModel):
    """Boundary conditions for the simulation."""

    initial_soc: float = Field(gt=0, le=1, default=1)
    initial_cell_temperature: float | None = None  # default to TAmbient
    initial_velocity: float = 0
