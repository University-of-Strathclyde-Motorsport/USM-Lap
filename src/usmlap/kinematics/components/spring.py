"""Members which produce force in response to a change in displacement."""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Spring(ABC):
    """Produces force in response to a change in displacement."""

    static_length: float

    @abstractmethod
    def get_force(self, length: float) -> float: ...


@dataclass
class LinearSpring(Spring):
    """Produces force proportional to a change in displacement."""

    stiffness: float

    def get_force(self, length: float) -> float:
        return -self.stiffness * (length - self.static_length)
