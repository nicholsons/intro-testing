"""Stage 1: Load the data."""
from pathlib import Path

import pandas as pd


def load_data(csv_file: Path) -> pd.DataFrame:
    """Loads a CSV file into a DataFrame.

    Args:
        csv_file (Path): The path to the CSV file.

    Returns:
        pd.DataFrame: The data from the file.

    Raises:
        FileNotFoundError: If the file does not exist.
    """
    # if not Path(csv_file).is_file():
    #     raise FileNotFoundError(f"CSV file not found: {csv_file}")
    return pd.read_csv(csv_file)
