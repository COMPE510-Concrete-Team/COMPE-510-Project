from pathlib import Path
from ml_support.inspect_data import inspect_data
from ml_support.prepare_data import prepare_data
from ml_support.scale_data import scale_data
from ml_support.evaluate_model import evaluate_model
from ml_support.save_model import save_model
from knn_model.tune_knn import tune_knn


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

    # Train the KNN model.
    model = tune_knn(X_train_scaled, y_train)

    print("\nBest KNN model trained.")
    print("Model:", model)
    print("Number of neighbors:", model.n_neighbors)
    print("Weighting method:", model.weights)

    # Evaluate the model
    predictions, metrics = evaluate_model(model, X_test_scaled, y_test)

    # Save the model and its preprocessing information.
    knn_model_path = (
        Path(__file__).resolve().parents[2] / "models" / "concrete_knn_model.joblib"
    )

    save_model(
        model=model,
        scaler=scaler,
        feature_names=X_train.columns.tolist(),
        metrics=metrics,
        output_path=knn_model_path,
    )


if __name__ == "__main__":
    main()
