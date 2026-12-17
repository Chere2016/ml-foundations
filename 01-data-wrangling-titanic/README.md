# Titanic: data cleaning and exploration

I took the Titanic passenger list from Kaggle, fixed its missing values and looked at who survived. The work is in [notebooks/01_titanic.ipynb](notebooks/01_titanic.ipynb), with a comment on every step of the code.

![Survival rate by class and sex](outputs/chart1_survival_class_sex.png)

## Results

- Survival went from 96.8% for women in 1st class to 13.5% for men in 3rd class.
- People in small families survived more often than people travelling alone (57.9% and 30.4%). Most people alone were men, though, and among women the gap almost disappears (80.6% and 78.6%).
- I replaced a Python loop with NumPy and it ran about 50 times faster on 891,000 values.

## Skills used

- **pandas:** checking types, finding missing values, `groupby`, pivot tables
- **NumPy:** replacing a loop with array maths, and timing both
- **matplotlib and seaborn:** one chart per question

This is the first of a series of labs I am doing to become a machine learning, computer vision and AI engineer. Every model depends on the data it gets, so the series starts here.

## How I handled the missing values

| Column | Missing | What I did |
|---|---|---|
| Cabin | 77.1% | Dropped it and kept a yes/no column for whether a cabin was recorded |
| Age | 19.9% | Filled with the median age for the same class and sex, and marked the filled rows |
| Embarked | 2 rows | Filled with the most common port |

## Run it yourself

You need [uv](https://docs.astral.sh/uv/getting-started/installation/).

1. Install the packages:
   ```bash
   git clone https://github.com/Chere2016/ml-foundations.git
   cd ml-foundations/01-data-wrangling-titanic
   uv sync
   ```
2. Download `train.csv` from the [Kaggle Titanic page](https://www.kaggle.com/competitions/titanic/data) (you need a free account) and save it as `data/train.csv`.
3. Open `notebooks/01_titanic.ipynb` and run all cells.
