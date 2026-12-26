"""Main command-line interface for USMLap."""

import logging
from pathlib import Path

import typer
lazy import matplotlib.pyplot as plt

from usmlap.core.filepath import OUTPUT_ROOT
lazy from usmlap.io.filemap import OutingFileMap, SimFileMap, StudyFileMap
lazy from usmlap.io.parquet import read_parquet
lazy from usmlap.io.sim_folder import make_timestamped_folder
lazy from usmlap.io.test_load import (
    LoadableModelRegistry,
    test_load,
    test_load_all,
)
lazy from usmlap.plot.config.line import LineConfig
lazy from usmlap.plot.config.scatter import ScatterConfig
lazy from usmlap.plot.config.trackmap import TrackmapConfig
lazy from usmlap.plot.config.waveform import WaveformConfig
lazy from usmlap.plot.plots.line import plot_line
lazy from usmlap.plot.plots.scatter import plot_scatter
lazy from usmlap.plot.plots.trackmap import plot_trackmap
lazy from usmlap.plot.plots.waveform import plot_waveform
lazy from usmlap.plot.study_plots import generate_study_plots
lazy from usmlap.simulation.settings.simulation import SimSettings
lazy from usmlap.simulation.simulation import run_simulation, run_study
lazy from usmlap.simulation.study import Study
lazy from usmlap.solver.solution_channels import SolutionDelta

logger = logging.getLogger(__name__)

app = typer.Typer()


@app.command()
def hello() -> None:
    """Print a greeting to check the project has been correctly installed."""
    typer.echo("Hello from USM Lap!")


@app.command()
def simulate(yaml_path: Path, output_dir: Path = OUTPUT_ROOT) -> None:
    """Run a simulation from a .yaml file."""
    settings = SimSettings.from_file(yaml_path)
    output_path = make_timestamped_folder(output_dir, settings.sim_name)
    filemap = SimFileMap(output_path)
    run_simulation(settings, filemap)


@app.command()
def study(yaml_path: Path, output_dir: Path = OUTPUT_ROOT) -> None:
    """Run a study from a .yaml file."""
    study = Study.from_file(yaml_path)
    output_path = make_timestamped_folder(output_dir, study.study_name)
    filemap = StudyFileMap(output_path)
    run_study(study, filemap)


@app.command()
def load(model: str, filepath: Path) -> None:
    """Attempt to load an object from a file."""
    try:
        model_type = LoadableModelRegistry.get_or_raise(model)
    except KeyError as e:
        logger.error(e)
        raise typer.Exit(-1) from None
    test_load(model_type, filepath)


@app.command()
def load_all() -> None:
    """Test load objects from all files."""
    test_load_all()


@app.command()
def waveform(simulation: Path, config_file: Path) -> None:
    """Generate a waveform plot of a simulation."""
    filemap = OutingFileMap(simulation)
    data = read_parquet(filemap.parquet_file)
    plot_waveform(data, WaveformConfig.from_file(config_file))
    plt.show()


@app.command()
def line(
    simulation: Path, config_file: Path, outing: str | None = None
) -> None:
    """Generate a line plot of a simulation."""
    filemap = StudyFileMap(simulation)
    config = LineConfig.from_file(config_file)
    outing = outing or filemap.get_default_outing()
    plot_line(filemap, outing, config)
    plt.show()


@app.command()
def scatter(simulation: Path, config_file: Path) -> None:
    """Generate a scatter plot of a simulation."""
    filemap = OutingFileMap(simulation)
    data = read_parquet(filemap.parquet_file)
    plot_scatter(data, ScatterConfig.from_file(config_file))
    plt.show()


@app.command()
def trackmap(simulation: Path, config_file: Path) -> None:
    """Generate a trackmap plot of a simulation."""
    filemap = OutingFileMap(simulation)
    data = read_parquet(filemap.parquet_file)
    plot_trackmap(data, TrackmapConfig.from_file(config_file))
    plt.show()


@app.command()
def trackmap_delta(baseline: Path, other: Path, config_file: Path) -> None:
    """Generate a trackmap plot showing the delta between two simulations."""
    baseline_data = read_parquet(OutingFileMap(baseline).parquet_file)
    other_data = read_parquet(OutingFileMap(other).parquet_file)
    delta = SolutionDelta(baseline_data, other_data)
    config = TrackmapConfig.from_file(config_file)
    plot_trackmap(delta, config)
    plt.show()


@app.command()
def study_plots(filepath: Path) -> None:
    """Generate all plots for a study."""
    filemap = StudyFileMap(filepath)
    generate_study_plots(filemap)
