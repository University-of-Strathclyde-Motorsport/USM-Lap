"""This module contains code for simulating a Formula Student competition."""

from dataclasses import dataclass, field
from pathlib import Path

from pydantic import BaseModel, field_validator
from rich.progress import Progress

from usmlap.competition.events.acceleration import Acceleration
from usmlap.competition.events.autocross import Autocross
from usmlap.competition.events.endurance import Endurance
from usmlap.competition.events.event import EventInterface
from usmlap.competition.events.skidpad import Skidpad
from usmlap.competition.points import CompetitionData, CompetitionPoints
from usmlap.simulation.settings.simulation import SimSettings
from usmlap.solver.telemetry_solution import TelemetrySolution
from usmlap.vehicle.vehicle import Vehicle

DEFAULT_AUTOCROSS_TRACK = Path(r"data\tracks\FS AutoX Germany 2012.json")
DEFAULT_COMPETITION_DATASET = Path(r"data\competition\"FSG 2025 Hybrid.json")


type CompetitionSolutions = dict[str, TelemetrySolution]


@dataclass
class CompetitionResults:
    """Results of simulating a Formula Student competition."""

    points: CompetitionPoints
    solutions: CompetitionSolutions


class Competition(BaseModel):
    """Class for simulating a Formula Student competition.

    Attributes:
        autocross_track (Path): Track to use for autocross and endurance events.
        simulate_acceleration (bool): Whether to simulate the acceleration
            event.
        simulate_skidpad (bool): Whether to simulate the skidpad event.
        simulate_autocross (bool): Whether to simulate the autocross event.
        simulate_endurance (bool): Whether to simulate the endurance event.
        simulate_efficiency (bool): Whether to simulate the efficiency event.
        dataset (CompetitionData): Dataset to use for points calculation.
        competition_data (CompetitionData): Data loaded from ``dataset``.
        events (list[EventInterface]): List of events to simulate.

    """

    autocross_track: Path = DEFAULT_AUTOCROSS_TRACK
    simulate_acceleration: bool = True
    simulate_skidpad: bool = True
    simulate_autocross: bool = True
    simulate_endurance: bool = True
    simulate_efficiency: bool = True
    dataset: CompetitionData = CompetitionData.from_file(
        DEFAULT_COMPETITION_DATASET
    )
    events: list[EventInterface] = field(init=False, default_factory=list)

    @field_validator("dataset", mode="before")
    @classmethod
    def _initialise_dataset(cls, dataset: str) -> CompetitionData:
        return CompetitionData.initialise(dataset)

    def __post_init__(self, dataset: str) -> None:
        self._create_events()

    def _add_event(self, event: EventInterface) -> None:
        self.events.append(event)

    def _create_events(self) -> None:
        """Create competition events."""
        with Progress(transient=True) as progress:
            task = progress.add_task("Setting up events...")

            if self.simulate_acceleration:
                progress.update(task, description="Setting up Acceleration...")
                acceleration = Acceleration()
                self._add_event(acceleration)

            if self.simulate_skidpad:
                progress.update(task, description="Setting up Skidpad...")
                skidpad = Skidpad()
                self._add_event(skidpad)

            if self.simulate_autocross:
                progress.update(task, description="Setting up Autocross...")
                autocross = Autocross(track_file=self.autocross_track)
                self._add_event(autocross)

            if self.simulate_endurance:
                progress.update(task, description="Setting up Endurance...")
                endurance = Endurance(
                    track_file=self.autocross_track,
                    simulate_efficiency=self.simulate_efficiency,
                )
                self._add_event(endurance)

    def simulate(
        self, vehicle: Vehicle, settings: SimSettings
    ) -> CompetitionResults:
        """Simulate a Formula Student competition.

        Args:
            vehicle (Vehicle): The vehicle to simulate.
            settings (SimSettings): Settings for the simulation.

        Returns:
            CompetitionResults: Dictionary of points scored in all simulated
                events.

        """
        competition_results: CompetitionSolutions = {}
        competition_points: CompetitionPoints = {}

        with Progress(transient=True) as progress:
            task = progress.add_task(
                "Simulating competition...",
                total=len(self.events),
            )

            for event in self.events:
                progress.update(
                    task,
                    description=f"Simulating {event.label}...",
                )

                event_solution = event.simulate_event(vehicle, settings)
                competition_results[event.label] = event_solution

                event_points = event.calculate_points(
                    event_solution, self.dataset
                )
                competition_points.update(event_points)

                progress.advance(task)

        return CompetitionResults(competition_points, competition_results)
