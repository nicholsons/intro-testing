"""Stage 2: Explore the data with pandas.

Each function returns data (a DataFrame, dict or list), not text. Turning the results into a
readable report is the job of report.py, so these functions can be tested by checking values.
"""
import pandas as pd

# Columns with a small set of repeating values
CATEGORICAL_COLUMNS = ["type", "disabilities_included"]
DATE_COLUMNS = ["start", "end"]
DATE_FORMAT = "%d/%m/%Y"


def explore_overview(df: pd.DataFrame) -> dict:
    """Describes the size of the data and the column data types.

    Returns:
        dict: With the keys:
            - "rows" (int): the number of rows
            - "columns" (int): the number of columns
            - "memory_kb" (float): the memory used by the DataFrame, in KB
            - "column_info" (pd.DataFrame): one row per column, with the columns
              "dtype", "non-null count" and "unique values"
    """
    column_info = pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "non-null count": df.count(),
        "unique values": df.nunique(),
    })
    column_info.index.name = "column"
    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "memory_kb": df.memory_usage(deep=True).sum() / 1024,
        "column_info": column_info,
    }


def explore_head_tail(df: pd.DataFrame, n: int = 5) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Returns the first n rows and the last n rows, as two DataFrames."""
    return df.head(n), df.tail(n)


def explore_numeric(df: pd.DataFrame) -> pd.DataFrame:
    """Returns summary statistics for the numeric columns, one row per column."""
    stats = df.describe(include="number").T
    stats.index.name = "column"
    return stats


def explore_text(df: pd.DataFrame) -> pd.DataFrame:
    """Returns summary statistics for the text (object) columns, one row per column."""
    stats = df.describe(exclude="number").T
    stats.index.name = "column"
    return stats


def explore_categorical(df: pd.DataFrame, columns: list[str]) -> dict[str, pd.Series]:
    """Counts the distinct values in each of the given columns.

    Returns:
        dict[str, pd.Series]: Maps each column name to its value counts (value -> count),
        with missing values counted too.
    """
    pass


def explore_missing(df: pd.DataFrame) -> pd.DataFrame:
    """Counts the missing values in each column.

    Returns:
        pd.DataFrame: One row per column of df, with the columns:
            - "missing" (int): the number of missing values
            - "percent" (float): the percentage of values that are missing, from 0 to 100
    """
    pass


def explore_quality(df: pd.DataFrame) -> list[str]:
    """Checks for common data quality issues.

    Returns:
        list[str]: One short description per issue found, e.g. "2 duplicate rows".
        An empty list means no issues were found.
    """
    pass


def explore_correlation(df: pd.DataFrame) -> pd.DataFrame:
    """Returns the correlation matrix of the numeric columns."""
    pass
