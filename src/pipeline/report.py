"""Stage 3: Write the report.

The format_* functions each take the result of one explore_* function and turn it into a plain
text section. write_report joins the sections and saves them to a file.
"""
from pathlib import Path

import pandas as pd

# Long text values (e.g. highlights) are cut to this width so tables stay readable
MAX_COL_WIDTH = 30


def section(title: str, *parts: str) -> str:
    """Joins a title, underlined with = signs, and the body parts into one block of text."""
    return "\n\n".join([f"{title}\n{'=' * len(title)}", *parts])


def table(df: pd.DataFrame | pd.Series) -> str:
    """Converts a DataFrame or Series to a plain text table using pandas."""
    if isinstance(df, pd.Series):
        # Series.to_string has no max_colwidth option, so convert it to a one-column DataFrame
        df = df.to_frame()
    return df.to_string(max_colwidth=MAX_COL_WIDTH)


def format_overview(overview: dict) -> str:
    """Formats the result of explore_overview."""
    summary = (
        f"Rows: {overview['rows']}\n"
        f"Columns: {overview['columns']}\n"
        f"Memory usage: {overview['memory_kb']:,.1f} KB"
    )
    return section("Overview", summary, "Columns:", table(overview["column_info"]))


def format_head_tail(head: pd.DataFrame, tail: pd.DataFrame) -> str:
    """Formats the result of explore_head_tail."""
    return section(
        "Sample rows",
        f"First {len(head)} rows:", table(head),
        f"Last {len(tail)} rows:", table(tail),
    )


def format_numeric(stats: pd.DataFrame) -> str:
    """Formats the result of explore_numeric."""
    return section("Numeric columns", table(stats))


def format_text(stats: pd.DataFrame) -> str:
    """Formats the result of explore_text."""
    return section("Text columns", table(stats))


def format_categorical(counts: dict[str, pd.Series]) -> str:
    """Formats the result of explore_categorical, with one table per column."""
    parts = [f"{column}:\n{table(values)}" for column, values in counts.items()]
    return section("Categorical columns", *parts)


def format_missing(missing: pd.DataFrame) -> str:
    """Formats the result of explore_missing, with percentages to 1 decimal place."""
    return section("Missing values", table(missing.round({"percent": 1})))


def format_quality(issues: list[str]) -> str:
    """Formats the result of explore_quality as a bulleted list."""
    body = "\n".join(f"- {issue}" for issue in issues) if issues else "No issues found."
    return section("Data quality", body)


def format_correlation(corr: pd.DataFrame) -> str:
    """Formats the result of explore_correlation, rounded to 2 decimal places."""
    return section("Correlation", table(corr.round(2)))


def write_report(sections: list[str], report_file: Path, source: Path) -> None:
    """Writes the report sections to a plain text file.

    Args:
        sections (list[str]): Text strings, one per section.
        report_file (Path): The text file to write.
        source (Path): The data file that was explored, named in the report title.
    """
    report_file.parent.mkdir(parents=True, exist_ok=True)
    title = f"DATA EXPLORATION REPORT: {source.name}"
    report_file.write_text("\n\n\n".join([title, *sections]) + "\n", encoding="utf-8")
