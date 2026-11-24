from prepare_data import prepare_data
from inspect_data import inspect_data


def main() -> None:
    """Prepare data for model training"""

    # Inspect the raw data and create the cleaned dataset first
    inspect_data(overwrite_processed=False)

    # Load the cleaned dataset and split it.
    X_train, X_test, y_train, y_test = prepare_data()

    print("Training data loaded.")
    print("X_train shape:", X_train.shape)
    print("X_test shape:", X_test.shape)
    print("y_train shape:", y_train.shape)
    print("y_test shape:", y_test.shape)


if __name__ == "__main__":
    main()
