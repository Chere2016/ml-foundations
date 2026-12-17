"""Terminal command: clean-titanic input.csv output.csv"""

# argparse reads what the user types after the command
import argparse

# pandas reads and writes the CSV files
import pandas as pd

# the cleaning function from this package
from titanic_pipeline.cleaning import clean_titanic


def main() -> None:
    """Read a CSV file, clean it and save the result."""
    # set up the command and its help text
    parser = argparse.ArgumentParser(description="Clean the Titanic passenger data.")
    # first value: the file to read
    parser.add_argument("input", help="path to the raw train.csv")
    # second value: the file to write
    parser.add_argument("output", help="path for the cleaned CSV")
    # read the values the user typed
    args = parser.parse_args()

    # load the raw file
    raw = pd.read_csv(args.input)
    # clean it
    clean = clean_titanic(raw)
    # save it without the row numbers
    clean.to_csv(args.output, index=False)

    # count the empty cells before and after
    before, after = raw.isna().sum().sum(), clean.isna().sum().sum()
    # tell the user what happened
    print(f"Saved {len(clean)} rows to {args.output}. Missing values: {before} -> {after}")
