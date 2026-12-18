# ML foundations

[![checks](https://github.com/Chere2016/ml-foundations/actions/workflows/checks.yml/badge.svg)](https://github.com/Chere2016/ml-foundations/actions/workflows/checks.yml)

The first track of my path to becoming a machine learning, computer vision and AI engineer. These labs cover the basics every later project depends on: clean data, tested code, the maths behind training a model, and training a neural network in PyTorch.

| Lab | What it shows | Main result |
|---|---|---|
| [01. Data wrangling](01-data-wrangling-titanic) | Cleaning messy data and answering questions with pandas | Survival ranged from 96.8% (1st-class women) to 13.5% (3rd-class men); NumPy about 50 times faster than a loop |
| [02. Tested data pipeline](02-tested-data-pipeline) | Turning notebook code into a tested package, with checks on every push | 5 tests that caught every bug I added on purpose |
| [03. Gradient descent from scratch](03-gradient-descent-from-scratch) | Linear and logistic regression written by hand in NumPy | 80.4% test accuracy, the same as scikit-learn |
| [04. PyTorch training loop](04-pytorch-mnist) | A neural network trained with a training loop I wrote myself | 98.04% on handwritten digits, 88.88% on clothes |

![Loss curves for three learning rates](03-gradient-descent-from-scratch/outputs/chart2_learning_rates.png)

## Run a lab

Each lab folder runs on its own. You need [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone https://github.com/Chere2016/ml-foundations.git
cd ml-foundations/01-data-wrangling-titanic
uv sync
```

The data is not in this repo. Each lab's README says where to download it.

## Tools

Python, NumPy, pandas, matplotlib, seaborn, scikit-learn, PyTorch, pytest, ruff, uv, Git and GitHub Actions.
