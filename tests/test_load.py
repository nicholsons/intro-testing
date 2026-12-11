"""Tests for the load stage (src/pipeline/load.py)."""
from pathlib import Path

import pandas as pd
import pytest

from pipeline.load import load_data

# The path is written out here rather than imported from the app, so the test doesn't depend on
# the code it is testing to find its input.
CSV_FILE = Path(__file__).parents[1] / "src" / "pipeline" / "data" / "paralympics_raw.csv"


# Question: what if the file rows/columns change?
def test_load_data_returns_dataframe_for_valid_file():
    """
    GIVEN a path to a CSV file that exists
    WHEN load_data is called with that path
    THEN it returns a DataFrame that contains the file's 32 rows and 15 columns
    """
    # Arrange & Act
    df = load_data(CSV_FILE)

    # Assert
    assert isinstance(df, pd.DataFrame)
    assert df.shape == (32, 15)


# Question: does the following pass when we don't explicitly handle FileNotFoundError in load_data?
# Lookup the documentation for pd.read_csv() - does this specify it raises an exception if the file doesn't exist?
def test_load_data_raises_error_for_missing_file():
    """
    GIVEN a path to a CSV file that does not exist
    WHEN load_data is called with that path
    THEN a FileNotFoundError is raised
    """
    missing_file = Path("does_not_exist.csv")

    with pytest.raises(FileNotFoundError):
        load_data(missing_file)

