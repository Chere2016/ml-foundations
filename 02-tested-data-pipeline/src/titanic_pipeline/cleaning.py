"""Cleaning step for the Titanic passenger data."""

# pandas works with tables
import pandas as pd


def clean_titanic(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of the passenger table with no missing values.

    Cabin is replaced by HasCabin, empty ages get the median age of the same
    class and sex, and empty ports get the most common port.
    """
    # work on a copy so the table passed in stays the same
    clean = df.copy()

    # True if a cabin was recorded
    clean["HasCabin"] = clean["Cabin"].notna()

    # True if the age was missing, saved before filling anything
    clean["AgeMissing"] = clean["Age"].isna()

    # remove the Cabin column, it is mostly empty
    clean = clean.drop(columns="Cabin")

    # median of all known ages, used only if a whole group has no known age
    overall_median = clean["Age"].median()

    # for every passenger, get the median age of their class and sex
    group_median = clean.groupby(["Pclass", "Sex"])["Age"].transform("median")

    # fill empty ages with the group median, then with the overall median if still empty
    clean["Age"] = clean["Age"].fillna(group_median).fillna(overall_median)

    # find the most common port, [0] takes the first one if there is a tie
    common_port = clean["Embarked"].mode()[0]

    # put that port in the empty cells
    clean["Embarked"] = clean["Embarked"].fillna(common_port)

    # give the cleaned table back
    return clean
