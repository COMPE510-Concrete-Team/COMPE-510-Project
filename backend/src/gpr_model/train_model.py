from pathlib import Path

from ml_support.inspect_data import inspect_data
from ml_support.prepare_data import prepare_data
from ml_support.scale_data import scale_data
from ml_support.evaluate_model import evaluate_model
from ml_support.save_model import save_model

from gpr_model.gpr_model import train_gpr


def main() -> None:
    """
    Prepare data and train
    Gaussian Process Regression model.
    """

    inspect_data(overwrite_processed=False)

    X_train, X_test, y_train, y_test = prepare_data()

    print("Training data loaded.")
    print("X_train shape:", X_train.shape)
    print("X_test shape:", X_test.shape)
    print("y_train shape:", y_train.shape)
    print("y_test shape:", y_test.shape)

    X_train_scaled, X_test_scaled, scaler = scale_data(
        X_train,
        X_test,
    )

    print("\nFeature scaling complete.")

    model = train_gpr(
        X_train_scaled,
        y_train,
    )

    print("\nGPR model trained.")
    print("Model:", model)

    predictions, metrics = evaluate_model(
        model,
        X_test_scaled,
        y_test,
    )

    gpr_model_path = (
        Path(__file__).resolve().parents[2]
        / "models"
        / "concrete_gpr_model.joblib"
    )

    save_model(
        model=model,
        scaler=scaler,
        feature_names=X_train.columns.tolist(),
        metrics=metrics,
        output_path=gpr_model_path,
    )


if __name__ == "__main__":
    main()