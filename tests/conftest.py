"""
conftest.py is a special file that pytest finds and loads on its own.
It's where you put test setup that several test files share, mainly fixtures,
without having to import it anywhere.

What it's most commonly used for:
- Shared fixtures:
  - A fixture is a function marked with @pytest.fixture that gives tests something they need.
  - Any test in the same folder or below can use it just by naming it as a parameter.
- Scope by location:
  - A conftest.py applies to its own directory and the ones below it.
  - tests/conftest.py covers all your tests
  - a conftest.py in a subfolder would only cover that subfolder
"""
from pathlib import Path

import pandas as pd
import pytest


# This fixture makes the test data available to all tests in this folder and below.
@pytest.fixture
def raw_df():
    return pd.read_csv(Path(__file__).parents[1] / "src/pipeline/data/paralympics_raw.csv")

# This fixture builds a small known DataFrame to use with the explore_* functions.
# You know every value, so expected results are clear, the tests are fast, and you can add edge
# cases on purpose, like a missing value or a duplicate row
@pytest.fixture
def small_df():
    return pd.DataFrame({
        "type": ["summer", "winter", None],
        "start": ["01/09/2012", "07/03/2014", "24/08/2016"],
        "participants": [4302, 547, 4328],
    })