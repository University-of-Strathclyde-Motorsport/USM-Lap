"""Code for profiling the performance of the simulation."""

import cProfile
import pstats
from pathlib import Path

from usmlap.simulation.settings.simulation import SimSettings
from usmlap.simulation.simulation import simulate  # noqa: S1128 F401
from usmlap.track.mesh_generation import generate_mesh
from usmlap.track.track_data import TrackData
from usmlap.vehicle.vehicle import Vehicle

track_data = TrackData.from_file(
    Path(r"data/tracks/FS AutoX Germany 2012.json")
)
settings = SimSettings.from_file(Path(r"sims/basic_simulation.yaml"))
mesh = generate_mesh(settings.outings[0].track)

vehicle = Vehicle.from_file(Path(r"data/vehicles/USM23 Baseline.json"))
settings = SimSettings.from_file(Path("sims/basic_simulation.yaml"))

cProfile.run(statement="simulate(vehicle, mesh, settings)", filename="restats")
p = pstats.Stats("restats")
p.strip_dirs().sort_stats(pstats.SortKey.TIME).print_stats()
