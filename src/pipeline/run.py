"""Runs the pipeline stages in order."""
from pathlib import Path

from pipeline.explore import (
    CATEGORICAL_COLUMNS,
    explore_categorical,
    explore_correlation,
    explore_head_tail,
    explore_missing,
    explore_numeric,
    explore_overview,
    explore_quality,
    explore_text,
)
from pipeline.load import load_data
from pipeline.report import (
    format_categorical,
    format_correlation,
    format_head_tail,
    format_missing,
    format_numeric,
    format_overview,
    format_quality,
    format_text,
    write_report,
)

# run.py is in src/pipeline/, so go up two levels to the project root
PROJECT_ROOT = Path(__file__).parents[2]
# The raw data lives in the package's own data/ folder, next to this file
RAW_CSV_FILE = Path(__file__).parent / "data" / "paralympics_raw.csv"
REPORT_FILE = PROJECT_ROOT / "reports" / "paralympics_raw_exploration.txt"


def run_pipeline(csv_file: Path = RAW_CSV_FILE, report_file: Path = REPORT_FILE) -> Path:
    """Runs the load, explore and report stages.

    Each explore_* function returns data, and the matching format_* function turns it into a
    text section, so sections can be added, removed or reordered in the ``sections`` list.

    Args:
        csv_file (Path): The CSV file to explore.
        report_file (Path): Where to write the text report.

    Returns:
        Path: The path of the report that was written.
    """
    df = load_data(csv_file)
    sections = [
        format_overview(explore_overview(df)),
        format_head_tail(*explore_head_tail(df)),
        format_missing(explore_missing(df)),
        format_numeric(explore_numeric(df)),
        format_text(explore_text(df)),
        format_categorical(explore_categorical(df, CATEGORICAL_COLUMNS)),
        format_quality(explore_quality(df)),
        format_correlation(explore_correlation(df)),
    ]
    write_report(sections, report_file, csv_file)
    return report_file
