"""
Utilities for creating plots and visualizations.
"""

import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from typing import Optional, Tuple

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.dpi'] = 300
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['font.size'] = 10


def setup_plot_style() -> None:
    """Configure the default plot style."""
    sns.set_palette("husl")
    plt.rcParams['figure.figsize'] = (10, 6)
    plt.rcParams['axes.labelsize'] = 12
    plt.rcParams['axes.titlesize'] = 14
    plt.rcParams['xtick.labelsize'] = 10
    plt.rcParams['ytick.labelsize'] = 10
    plt.rcParams['legend.fontsize'] = 10


def save_figure(
    fig: plt.Figure,
    filename: str,
    figures_dir: Path,
    chapter: Optional[str] = None,
    dpi: int = 300,
    bbox_inches: str = 'tight'
) -> None:
    """
    Save a matplotlib figure to file.

    Args:
        fig: Matplotlib figure to save
        filename: Name of the file
        figures_dir: Base figures directory
        chapter: Chapter subdirectory (e.g., 'chapter-04')
        dpi: Resolution in dots per inch
        bbox_inches: Bbox setting for savefig
    """
    if chapter:
        save_dir = figures_dir / chapter
    else:
        save_dir = figures_dir

    save_dir.mkdir(parents=True, exist_ok=True)
    save_path = save_dir / filename

    fig.savefig(save_path, dpi=dpi, bbox_inches=bbox_inches)
    print(f"Figure saved to: {save_path}")


def create_subplots(
    nrows: int = 1,
    ncols: int = 1,
    figsize: Optional[Tuple[int, int]] = None,
    **kwargs
) -> Tuple[plt.Figure, plt.Axes]:
    """
    Create a figure with subplots.

    Args:
        nrows: Number of rows
        ncols: Number of columns
        figsize: Figure size (width, height)
        **kwargs: Additional arguments for plt.subplots

    Returns:
        Figure and axes objects
    """
    if figsize is None:
        figsize = (6 * ncols, 4 * nrows)

    return plt.subplots(nrows=nrows, ncols=ncols, figsize=figsize, **kwargs)
