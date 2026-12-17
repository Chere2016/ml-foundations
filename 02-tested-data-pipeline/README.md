# Titanic data pipeline

[![checks](https://github.com/Chere2016/ml-foundations/actions/workflows/checks.yml/badge.svg)](https://github.com/Chere2016/ml-foundations/actions/workflows/checks.yml)

In my [first lab](../01-data-wrangling-titanic) I cleaned the Titanic passenger data in a notebook. Here I turned that code into a small Python package with tests. GitHub runs the checks on every push.

![How the project works: the raw CSV goes through clean_titanic() to a clean CSV, tests check the function, and GitHub Actions runs the tests on every push](docs/pipeline.png)

## Results

- The function fills all 866 empty cells or removes their column, and keeps all 891 passengers. The table is identical to the one from my notebook.
- There are 5 tests. I also broke the code on purpose in 4 ways, for example by using the mean instead of the median, and the tests caught each one.
- Anyone can install the same package versions with one command.

## Run it yourself

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). It also installs Python if you don't have the right version.

```bash
git clone https://github.com/Chere2016/ml-foundations.git
cd ml-foundations/02-tested-data-pipeline
uv sync
uv run pytest
```

The tests use a small made-up table, so they work without the Kaggle file. To clean the real data, download `train.csv` from the [Kaggle Titanic page](https://www.kaggle.com/competitions/titanic/data), save it in a folder called `data` and run:

```bash
uv run clean-titanic data/train.csv data/clean.csv
```

Or use it in Python:

```python
from titanic_pipeline import clean_titanic

clean = clean_titanic(raw)
```

## What is in here

| Path | What it is |
|---|---|
| `src/titanic_pipeline/cleaning.py` | The cleaning function |
| `src/titanic_pipeline/cli.py` | The `clean-titanic` terminal command |
| `tests/` | The tests |
| `notebooks/` | A short example with the real data |
| `docs/` | The diagram above |
| `pyproject.toml` and `uv.lock` | The project settings and exact package versions |
| [`../.github/workflows/checks.yml`](../.github/workflows/checks.yml) | The checks GitHub runs: ruff (code style) and pytest |

## Skills used

Git branches and pull requests, Python packaging with uv, testing with pytest, and automatic checks with GitHub Actions.
