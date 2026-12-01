from pathlib import Path

import pandas as pd

from ml_support.inspect_data import inspect_data
from ml_support.prepare_data import prepare_data
from ml_support.scale_data import scale_data
from ml_support.evaluate_model import evaluate_model
from ml_support.save_model import save_model
from gradient_boosting_model.tune_gradient_boosting import tune_gradient_boosting


def main() -> None:
    """Train, evaluate, and save the Gradient Boosting model."""

    # Inspect the raw data and create the cleaned dataset first.
    inspect_data(overwrite_processed=False)

    # Load the cleaned dataset and split it (same split as the other models).
    X_train, X_test, y_train, y_test = prepare_data()

    print("Training data loaded.")
    print("X_train shape:", X_train.shape)
    print("X_test shape:", X_test.shape)

    # Scale the input features. Trees do not need scaling, but the backend
    # applies the saved scaler to every model's input, so we keep the same
    # pipeline as the other models.
    X_train_scaled, X_test_scaled, scaler = scale_data(X_train, X_test)

    print("\nFeature scaling complete.")

    # Tune and train the Gradient Boosting model.
    model = tune_gradient_boosting(X_train_scaled, y_train)

    print("\nBest Gradient Boosting model trained.")
    print("Number of trees:", model.n_estimators)
    print("Learning rate:", model.learning_rate)
    print("Max depth:", model.max_depth)
    print("Subsample:", model.subsample)

    # Evaluate the model on the held-out test set.
    predictions, metrics = evaluate_model(model, X_test_scaled, y_test)

    # Show how much each ingredient contributed to the trees' decisions.
    importances = pd.Series(
        model.feature_importances_,
        index=X_train.columns,
    ).sort_values(ascending=False)

    print("\nFeature importance:")
    for feature, importance in importances.items():
        print(f"{importance:.3f}  {feature}")

    # Save the model and its preprocessing information.
    gradient_boosting_model_path = (
        Path(__file__).resolve().parents[2]
        / "models"
        / "concrete_gradient_boosting_model.joblib"
    )

    save_model(
        model=model,
        scaler=scaler,
        feature_names=X_train.columns.tolist(),
        metrics=metrics,
        output_path=gradient_boosting_model_path,
    )


if __name__ == "__main__":
    main()
