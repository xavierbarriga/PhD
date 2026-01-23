"""
Helper functions used across the project.
"""

import numpy as np
import pandas as pd
from pathlib import Path
from typing import Union


def load_data(file_path: Union[str, Path]) -> pd.DataFrame:
    """
    Load data from a file.

    Args:
        file_path: Path to the data file

    Returns:
        DataFrame with the loaded data
    """
    file_path = Path(file_path)

    if file_path.suffix == '.csv':
        return pd.read_csv(file_path)
    elif file_path.suffix in ['.xlsx', '.xls']:
        return pd.read_excel(file_path)
    elif file_path.suffix == '.parquet':
        return pd.read_parquet(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_path.suffix}")


def save_data(df: pd.DataFrame, file_path: Union[str, Path]) -> None:
    """
    Save DataFrame to a file.

    Args:
        df: DataFrame to save
        file_path: Path where to save the file
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    if file_path.suffix == '.csv':
        df.to_csv(file_path, index=False)
    elif file_path.suffix in ['.xlsx', '.xls']:
        df.to_excel(file_path, index=False)
    elif file_path.suffix == '.parquet':
        df.to_parquet(file_path, index=False)
    else:
        raise ValueError(f"Unsupported file format: {file_path.suffix}")


def set_random_seed(seed: int = 42) -> None:
    """
    Set random seed for reproducibility.

    Args:
        seed: Random seed value
    """
    np.random.seed(seed)
    # Add other libraries as needed (torch, tensorflow, etc.)
