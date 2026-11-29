from pathlib import Path

import pandas as pd


BACKEND_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = BACKEND_DIR / "data" / "Concrete_Data.xls"
PROCESSED_DATA_PATH = BACKEND_DIR / "data" / "Concrete_Data_cleaned.csv"


def inspect_data(overwrite_processed: bool = False) -> None:
    """Inspect the raw data and create the cleaned dataset."""

    data = pd.read_excel(DATA_PATH, engine="calamine")

    print("Original dataset shape:", data.shape)

    print("\nColumn names:")
    for number, column in enumerate(data.columns, start=1):
        print(f"{number}. {column}")

    print("\nDuplicate rows:")
    print(data.duplicated().sum())

    print("\nNegative-value rows:")
    print((data < 0).any(axis=1).sum())

    print("\nMissing values:")
    print(data.isna().sum())

    print("\nData types:")
    print(data.dtypes)

    print("\nSummary statistics:")
    print(data.describe())

    # Remove exact duplicate rows from the processed dataset.
    processed_data = data.drop_duplicates().reset_index(drop=True)

    print("\nProcessed dataset shape:", processed_data.shape)

    if PROCESSED_DATA_PATH.exists() and not overwrite_processed:
        print(
            f"\nProcessed dataset already exists. Skipped saving: {PROCESSED_DATA_PATH}"
        )
        return

    # Save the processed dataset for later model preparation.
    processed_data.to_csv(PROCESSED_DATA_PATH, index=False)

    print(f"\nProcessed dataset saved to: {PROCESSED_DATA_PATH}")


if __name__ == "__main__":
    inspect_data()
