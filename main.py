from config import DATASET_PATH, OUTPUT_PATH
from data_loader import load_dataset
from cleaning import standardize_columns, lowercase_categoricals
from preprocessing import (
    convert_types,
    convert_to_categories,
    handle_missing_values
)
from output import save_dataset


# Entry point of the data pipeline.
# This script orchestrates the full workflow:
# loading data, cleaning, preprocessing, and saving the final dataset.
def main():
    df = load_dataset(DATASET_PATH)

    df = standardize_columns(df)
    df = lowercase_categoricals(df)

    df = convert_types(df)
    df = convert_to_categories(df)

    df = handle_missing_values(df)

    save_dataset(df, OUTPUT_PATH)


if __name__ == "__main__":
    main()
