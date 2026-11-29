from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


BACKEND_DIR = Path(__file__).resolve().parents[2]

DATA_PATH = BACKEND_DIR / "data" / "Concrete_Data_cleaned.csv"


def prepare_data() -> pd.DataFrame:
    """Load the dataset and separate inputs from the target."""

    data = pd.read_csv(DATA_PATH)
    # Select all rows and all columns except the last one as inputs
    X = data.iloc[:, :-1]
    y = data.iloc[:, -1]

    # Split the dataset into training and testing sets, with 20% of the data reserved for testing.
    # The random_state parameter ensures that the split is reproducible.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=43
    )

    print("Training input shape:", X_train.shape)
    print("Testing input shape:", X_test.shape)
    print("Training target shape:", y_train.shape)
    print("Testing target shape:", y_test.shape)

    return X_train, X_test, y_train, y_test


if __name__ == "__main__":
    prepare_data()
