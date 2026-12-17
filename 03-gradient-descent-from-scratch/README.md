# Gradient descent from scratch

I wrote linear regression and logistic regression by hand in NumPy, trained them with gradient descent, and checked my logistic regression against scikit-learn on the Titanic data. The work is in [notebooks/01_math_in_code.ipynb](notebooks/01_math_in_code.ipynb), with a comment on every line of code.

![Loss curves for three learning rates](outputs/chart2_learning_rates.png)

## Results

| What I checked | Result |
|---|---|
| Linear regression vs the exact solution | Same line: slope 3.165, intercept 3.845 |
| My gradient formula vs a numerical check | Same to 6 decimal places |
| Learning rate 0.1 | Within 1% of the best loss after about 60 steps |
| Learning rate 0.01 (10 times smaller) | Needs about 630 steps, 10 times more |
| Learning rate 1.0 (10 times bigger) | Explodes: the loss passes a trillion after 10 steps |
| My logistic regression vs scikit-learn | 80.4% test accuracy for both, weights within 0.001 |

Always guessing "died" gives 61.5%, so both models learn something real.

## What I learned

- Gradient descent is a loop: predict, measure the loss, work out the gradient and take a small step downhill.
- For this data, training works with a learning rate up to about 0.46 and explodes from 0.47. Scaling the features changes that limit.
- The fill-in values and scaling must come from the training data only. Otherwise the test score looks better than it is.
- `.fit()` in scikit-learn finds the same weights as my loop. It just uses a faster method to get there.

![Weights of the logistic regression](outputs/chart4_weights.png)

## Run it yourself

You need [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone https://github.com/Chere2016/ml-foundations.git
cd ml-foundations/03-gradient-descent-from-scratch
uv sync
```

Download `train.csv` from the [Kaggle Titanic page](https://www.kaggle.com/competitions/titanic/data) (you need a free account) and save it as `data/train.csv`. Then open the notebook and run all cells.

## Skills used

NumPy, the maths of gradient descent, logistic regression, train and test splits without data leakage, and scikit-learn.
