from pathlib import Path

import joblib


MODEL_PATH = Path("models/concrete_knn_model.joblib")


def save_model(model, scaler, feature_names, metrics) -> None:
    """Save the trained model and its preprocessing information."""

    model_bundle = {
        "model": model,
        "scaler": scaler,
        "feature_names": feature_names,
        "metrics": metrics,
    }

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(model_bundle, MODEL_PATH)

    print(f"\nModel saved to: {MODEL_PATH}")


if __name__ == "__main__":
    save_model()
