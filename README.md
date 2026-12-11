# Introduction to testing with Pytest

This repository has a small, partially implemented, pipeline application that uses the paralympics
dataset.

The purpose is to demonstrate how to write tests for a pipeline application using Pytest.

1. Write a test (see test_load.py) and run it (`uv run pytest` / `un run pytest -v`)
2. Write a test that asserts an error is raised (see test_load.py)
3. Write a fixture and add it to conftest.py (see test_explore.py)
4. Write an integration test using load and explore (see test_integration.py)
5. Write a test that uses a mock (see test_main.py)
6. Report on coverage using pytest-cov

    - Coverage summary: `uv run pytest --cov=pipeline`
    - Coverage with the line numbers that weren't run:
      `uv run pytest --cov=pipeline --cov-report=term-missing`
    - HTML report: `uv run pytest --cov=pipeline --cov-report=html` This writes the report to
      htmlcov/. Open it with open htmlcov/index.html; click a file to see its run and missed lines
      highlighted.
7. Create a CI pipeline on GitHub Actions