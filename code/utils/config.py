"""
Configuration settings for the project.
"""

import os
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).parent.parent.parent

# Data directories
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
EXTERNAL_DATA_DIR = DATA_DIR / "external"

# Output directories
RESULTS_DIR = PROJECT_ROOT / "results"
TABLES_DIR = RESULTS_DIR / "tables"
PLOTS_DIR = RESULTS_DIR / "plots"
STATISTICS_DIR = RESULTS_DIR / "statistics"

# Figures directory
FIGURES_DIR = PROJECT_ROOT / "figures"

# Create directories if they don't exist
for directory in [RAW_DATA_DIR, PROCESSED_DATA_DIR, EXTERNAL_DATA_DIR,
                  TABLES_DIR, PLOTS_DIR, STATISTICS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Plotting settings
PLOT_DPI = 300
PLOT_FORMAT = 'png'
FIGURE_SIZE = (10, 6)

# Random seed for reproducibility
RANDOM_SEED = 42
