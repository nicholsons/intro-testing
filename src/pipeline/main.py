"""Runs the data exploration pipeline.

Run this file directly, e.g. from the project root:

    python src/pipeline/main.py
"""
from pipeline.run import run_pipeline


def main() -> None:
    """Runs the pipeline and prints where the report was saved."""
    report_file = run_pipeline()
    print(f"Report written to {report_file}")


if __name__ == "__main__":
    main()
