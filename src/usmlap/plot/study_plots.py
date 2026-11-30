"""This module generates plots of a study."""

from matplotlib.figure import Figure

from usmlap.core.filepath import PLOTS_ROOT
from usmlap.io.filemap import StudyFileMap
from usmlap.io.parquet import read_parquet
from usmlap.io.plots import save_figure
from usmlap.plot.config.line import LineConfig
from usmlap.plot.config.waveform import WaveformConfig
from usmlap.plot.plots.line import plot_line
from usmlap.plot.plots.waveform import plot_waveform
from usmlap.plot.studies import StudyLineConfig, StudyWaveform
from usmlap.simulation.study import Study


def generate_study_plots(study: StudyFileMap) -> None:
    """Generate all the plots for a study."""
    plot_settings = Study.from_file(study.study_file).plots
    for line_config in plot_settings.line:
        fig = plot_study_line(study, line_config)
        save_figure(fig, study.plots_folder / "line" / line_config.config)
    for waveform_config in plot_settings.waveform:
        fig = plot_study_waveform(study, waveform_config)
        save_figure(
            fig, study.plots_folder / "waveform" / waveform_config.config
        )


def plot_study_line(study: StudyFileMap, config: StudyLineConfig) -> Figure:
    """Create a line plot of sims in a study."""
    config_file = (PLOTS_ROOT / "line" / config.config).with_suffix(".yaml")
    return plot_line(study, config.outing_id, LineConfig.from_file(config_file))


def plot_study_waveform(study: StudyFileMap, config: StudyWaveform) -> Figure:
    """Plot a waveform of a set of sims in a study."""
    outings = [sim.get_outing(config.outing_id) for sim in study.sims]
    outings = [outing for outing in outings if outing is not None]
    data = [read_parquet(outing.parquet_file) for outing in outings]
    #  TODO: this is messy, i don't like it
    config_file = (PLOTS_ROOT / "waveform" / config.config).with_suffix(".yaml")
    return plot_waveform(data, WaveformConfig.from_file(config_file))
