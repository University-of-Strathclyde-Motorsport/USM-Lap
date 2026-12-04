"""Command-line interface for USMLap kinematics tools."""

from pathlib import Path

import typer

from usmlap.core.filepath import TEMPORARY_ROOT
from usmlap.io.plots import save_figure
from usmlap.kinematics.geometry.geometry_union import load_suspension_geometry

app = typer.Typer()

OUTPUT_PATH = typer.Option(None, "-o", "--output-path")


@app.command()
def plot_suspension(
    filepath: Path, output_path: Path | None = OUTPUT_PATH
) -> None:
    """Plot a suspension geometry file."""
    geometry = load_suspension_geometry(filepath)
    fig = geometry.plot_suspension()
    output_path = output_path or (
        TEMPORARY_ROOT / "suspension" / filepath.stem
    ).with_suffix(".png")
    save_figure(fig, output_path)
