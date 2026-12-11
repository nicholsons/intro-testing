""" Integration tests cover two or more stages of the pipeline, and they check that the stages work together correctly.
"""
from pathlib import Path

from pipeline.explore import explore_numeric, explore_overview, explore_text
from pipeline.load import load_data
from pipeline.run import run_pipeline

# Unlike the unit tests, integration tests use the app's own load_data on the real file rather than
# a fixture, so they are more like a real run of the app. The tests check that the stages fit
# together correctly, rather than checking the correctness of each stage in isolation.
CSV_FILE = Path(__file__).parents[1] / "src" / "pipeline" / "data" / "paralympics_raw.csv"


def test_loaded_data_is_split_into_numeric_and_text_columns():
    """
    GIVEN the raw paralympics CSV file
    WHEN it is loaded with load_data and explored with explore_overview, explore_numeric and explore_text
    THEN the overview counts every row and column that was loaded, and every column is
         summarised once, in either the numeric or the text statistics
    """
    df = load_data(CSV_FILE)

    overview = explore_overview(df)
    numeric = explore_numeric(df)
    text = explore_text(df)

    # The explore stage sees all the data the load stage read
    assert overview["rows"] == 32
    assert overview["columns"] == 15

    # load_data must read the number columns as numbers for explore_numeric to pick them up
    assert {"year", "participants", "sports"} <= set(numeric.index)
    assert {"type", "country", "host"} <= set(text.index)

    # Every column appears in exactly one of the two summaries
    assert set(numeric.index) | set(text.index) == set(df.columns)
    assert set(numeric.index).isdisjoint(text.index)


# This test fails until all the explore_* functions are implemented: the unfinished ones return
# None, and the matching format_* function can't format None.
def test_run_pipeline_writes_complete_report(tmp_path):
    """
    GIVEN the raw paralympics CSV file and a path for the report in an empty temporary folder
    WHEN run_pipeline is called
    THEN it writes the report to that path and returns the path, and the report has a title
         naming the data file followed by every section, in order
    """
    report_file = tmp_path / "report.txt"

    result = run_pipeline(CSV_FILE, report_file)

    assert result == report_file
    assert report_file.exists()

    report = report_file.read_text(encoding="utf-8")
    assert report.startswith("DATA EXPLORATION REPORT: paralympics_raw.csv")
    assert "Rows: 32" in report

    # Each section title appears once, in the order run_pipeline builds them
    titles = [
        "Overview",
        "Sample rows",
        "Missing values",
        "Numeric columns",
        "Text columns",
        "Categorical columns",
        "Data quality",
        "Correlation",
    ]
    positions = [report.find(f"{title}\n{'=' * len(title)}") for title in titles]
    assert -1 not in positions, "a section is missing from the report"
    assert positions == sorted(positions), "the sections are out of order"
