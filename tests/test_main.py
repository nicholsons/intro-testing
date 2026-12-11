"""Tests for the entry point (src/pipeline/main.py), using a mock.

A mock is a stand-in object that replaces a real dependency during a test. It does two jobs:
- it returns whatever the test tells it to (return_value), so the real code never runs
- it records how it was called, so the test can check the calls afterwards (assert_called_...)

main() only calls run_pipeline() and prints where the report went. Replacing run_pipeline with a
mock tests main's own behaviour without running the pipeline at all.
"""
from pathlib import Path
from unittest.mock import patch

from pipeline.main import main


def test_main_prints_report_location(capsys):
    """
    GIVEN run_pipeline is replaced by a mock that returns a fake report path
    WHEN main is called
    THEN it runs the pipeline once and prints where the report was written
    """
    # Patch the name where it is USED (pipeline.main), not where it is defined (pipeline.run).
    # main.py did `from pipeline.run import run_pipeline`, which copied the name into
    # pipeline.main, so patching "pipeline.run.run_pipeline" would leave main's copy unchanged
    # and the real pipeline would run.
    with patch("pipeline.main.run_pipeline", return_value=Path("reports/fake.txt")) as mock_run:
        main()

    # The mock recorded the call: main called run_pipeline exactly once, with no arguments
    mock_run.assert_called_once_with()

    # capsys is a built-in pytest fixture that captures what was printed
    assert capsys.readouterr().out == "Report written to reports/fake.txt\n"
