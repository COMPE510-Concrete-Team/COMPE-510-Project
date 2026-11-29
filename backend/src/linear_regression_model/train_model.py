from pathlib import Path
from ml_support.save_model import save_model
from ml_support.inspect_data import inspect_data
from ml_support.evaluate_model import evaluate_model
from ml_support.prepare_data import prepare_data
from ml_support.scale_data import scale_data
from linear_regression_model.linear_regression_model import train_linear_regression


def main() -> None:
    """Train and evaluate the Linear Regression model."""

    # Reuse the cleaned dataset if it already exists.
    inspect_data(overwrite_processed=False)

    # Load and split the data.
    X_train, X_test, y_train, y_test = prepare_data()

    print("Training data loaded.")
    print("X_train shape:", X_train.shape)
    print("X_test shape:", X_test.shape)

    # Use the same feature scaling as the KNN model.
    X_train_scaled, X_test_scaled, scaler = scale_data(
        X_train,
        X_test,
    )

    print("\nFeature scaling complete.")

    # Train the Linear Regression model.
    model = train_linear_regression(
        X_train_scaled,
        y_train,
    )

    print("\nLinear Regression model trained.")
    print("Model:", model)

    # Evaluate the model.
    predictions, metrics = evaluate_model(
        model,
        X_test_scaled,
        y_test,
    )

    # Save model

    model_path = (
        Path(__file__).resolve().parents[2]
        / "models"
        / "concrete_linear_regression_model.joblib"
    )

    save_model(
        model=model,
        scaler=scaler,
        feature_names=X_train.columns.tolist(),
        metrics=metrics,
        output_path=model_path,
    )


if __name__ == "__main__":
    main()
