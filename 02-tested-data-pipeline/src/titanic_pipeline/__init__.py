"""Cleaning step for the Titanic passenger data."""

# lets other files write: from titanic_pipeline import clean_titanic
from titanic_pipeline.cleaning import clean_titanic

# the public names of this package
__all__ = ["clean_titanic"]
