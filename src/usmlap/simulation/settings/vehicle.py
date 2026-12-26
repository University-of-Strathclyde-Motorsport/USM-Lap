"""Settings for the vehicle and vehicle model."""

from typing import Annotated

from pydantic import BaseModel, BeforeValidator, Field

from usmlap.model.environment import EnvironmentSettings
from usmlap.model.lambda_coefficients import LambdaCoefficients
from usmlap.model.vehicle_model import VehicleModelSettings
from usmlap.vehicle.vehicle import Vehicle


class VehicleSettings(BaseModel):
    """Settings for the vehicle and vehicle model."""

    parameters: Annotated[Vehicle, BeforeValidator(Vehicle.initialise)]
    vehicle_model: VehicleModelSettings = Field(
        default_factory=VehicleModelSettings
    )
    environment: EnvironmentSettings
    lambdas: LambdaCoefficients
