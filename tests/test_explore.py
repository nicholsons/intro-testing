"""Unit tests for the explore stage (src/pipeline/explore.py).

These use the small_df fixture from conftest.py: it has 3 rows and 3 columns, and the "type"
column has one missing value, so the expected results can be worked out by hand.

The explore_* functions return data, so the tests check values rather than searching text.
"""
import pandas as pd
import pytest

from pipeline.explore import explore_missing, explore_numeric, explore_overview


def test_explore_overview_counts_rows_and_columns(small_df):
    """
    GIVEN a DataFrame with 3 rows and 3 columns, where "type" has 1 missing value
    WHEN explore_overview is called
    THEN it reports 3 rows and 3 columns, and the column info has one row per column
         with the correct non-null count for "type"
    """
    result = explore_overview(small_df)

    assert result["rows"] == 3
    assert result["columns"] == 3
    assert list(result["column_info"].index) == list(small_df.columns)
    assert result["column_info"].loc["type", "non-null count"] == 2


def test_explore_numeric_only_includes_numeric_columns(small_df):
    """
    GIVEN a DataFrame with one numeric column ("participants") and two text columns
    WHEN explore_numeric is called
    THEN the statistics cover only "participants"
    """
    result = explore_numeric(small_df)

    assert list(result.index) == ["participants"]


# This test fails until explore_missing is implemented: the function currently just has `pass`,
# so it returns None instead of a DataFrame.
def test_explore_missing_counts_missing_values(small_df):
    """
    GIVEN a DataFrame where "type" has 1 missing value out of 3 and the other columns have none
    WHEN explore_missing is called
    THEN it returns a DataFrame with the count and percentage missing for each column
    """
    result = explore_missing(small_df)

    assert isinstance(result, pd.DataFrame)
    assert result.loc["type", "missing"] == 1
    assert result.loc["type", "percent"] == pytest.approx(100 / 3)
    assert result.loc["participants", "missing"] == 0
