"""A union type for initialising suspension geometries."""

from pathlib import Path
from typing import Annotated

from pydantic import Field, TypeAdapter

from usmlap.kinematics.geometry.decoupled_pushrod_on_upright import (
    DecoupledPushrodOnUpright,
)
from usmlap.kinematics.geometry.decoupled_pushrod_on_wishbone import (
    DecoupledPushrodOnWishbone,
)
from usmlap.kinematics.geometry.geometry_interface import SuspensionGeometry

SuspensionGeometryType = Annotated[
    DecoupledPushrodOnUpright | DecoupledPushrodOnWishbone,
    Field(discriminator="suspension_type"),
]

SUSPENSION_GEOMETRY_ADAPTER = TypeAdapter(SuspensionGeometryType)


def load_suspension_geometry(filepath: Path) -> SuspensionGeometry:
    """Load suspension geometry from a file."""
    return SUSPENSION_GEOMETRY_ADAPTER.validate_json(filepath.read_text())
