"""A simple data exploration pipeline for the Paralympics raw data.

The pipeline has three stages, each in its own module:

1. Load (``load.py``): read the raw CSV file into a pandas DataFrame.
2. Explore (``explore.py``): use pandas to describe the data and look for quality issues.
   Each function returns data (a DataFrame, dict or list), not text.
3. Report (``report.py``): format each exploration result as a text section and write the
   sections to a text file.

``run.py`` joins the stages together. Run the pipeline from the project root with:

    python src/pipeline/main.py
"""
from pipeline.run import run_pipeline

__all__ = ["run_pipeline"]
