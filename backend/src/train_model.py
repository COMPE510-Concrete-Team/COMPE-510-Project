from prepare_data import prepare_data
from inspect_data import inspect_data
from scale_data import scale_data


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

    # Scale the input features.
    X_train_scaled, X_test_scaled, scaler = scale_data(X_train, X_test)

    print("\nFeature scaling complete.")
    print("Scaled training input shape:", X_train_scaled.shape)
    print("Scaled testing input shape:", X_test_scaled.shape)


if __name__ == "__main__":
    main()
