"""This module contains code for working with filepaths."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).parents[3]
CONFIG_ROOT = PROJECT_ROOT / "config"
LIBRARY_ROOT = PROJECT_ROOT / "data"
PLOTS_ROOT = PROJECT_ROOT / "plots"
TEMPORARY_ROOT = PROJECT_ROOT / "tmp"
OUTPUT_ROOT = PROJECT_ROOT / "out"
SIMS_ROOT = PROJECT_ROOT / "sims"
