"""Tests for clean_titanic, using a small made-up table."""

# pandas builds the test table and compares tables
import pandas as pd

# pytest runs the tests
import pytest

# the function we are testing
from titanic_pipeline import clean_titanic


# a fixture prepares something that several tests need
@pytest.fixture
def raw() -> pd.DataFrame:
    """Six passengers with a gap in every column that has gaps in the real data."""
    # each list is one column, None means an empty cell
    return pd.DataFrame(
        {
            # four men in 3rd class, a woman in 1st class and a woman in 2nd class
            "Pclass": [3, 3, 3, 3, 1, 2],
            "Sex": ["male", "male", "male", "male", "female", "female"],
            # median of the men: 30, median of everyone: 45
            "Age": [20.0, 30.0, 70.0, None, None, 60.0],
            "Cabin": [None, None, None, None, "C85", None],
            # S is the most common port
            "Embarked": ["S", "S", "Q", None, "C", "S"],
        }
    )


def test_no_gaps_and_no_lost_rows(raw):
    """Every gap is filled and every passenger is kept."""
    # run the function
    clean = clean_titanic(raw)
    # no empty cells are left
    assert clean.isna().sum().sum() == 0
    # the number of passengers is the same
    assert len(clean) == len(raw)


def test_age_is_filled_with_group_median(raw):
    """Empty ages get the group median and known ages stay the same."""
    # run the function
    clean = clean_titanic(raw)
    # the man without an age gets 30, the median of his group (the mean would be 40)
    assert clean.loc[3, "Age"] == 30
    # the known ages did not change
    assert clean.loc[:2, "Age"].tolist() == [20, 30, 70]
    # only the two passengers without an age are marked
    assert clean["AgeMissing"].tolist() == [False, False, False, True, True, False]


def test_group_without_ages_gets_overall_median(raw):
    """If nobody in a group has a known age, the median of everyone is used."""
    # run the function
    clean = clean_titanic(raw)
    # she is the only woman in 1st class, so she gets the median of everyone
    assert clean.loc[4, "Age"] == 45


def test_port_and_cabin(raw):
    """The empty port gets the most common one and Cabin becomes HasCabin."""
    # run the function
    clean = clean_titanic(raw)
    # S is the most common port
    assert clean.loc[3, "Embarked"] == "S"
    # the old column is gone
    assert "Cabin" not in clean.columns
    # only the woman in 1st class has a cabin
    assert clean["HasCabin"].tolist() == [False, False, False, False, True, False]


def test_input_is_not_changed(raw):
    """The table passed in stays as it was."""
    # keep a copy to compare with
    before = raw.copy()
    # run the function
    clean_titanic(raw)
    # stop with an error if the two tables differ
    pd.testing.assert_frame_equal(raw, before)
