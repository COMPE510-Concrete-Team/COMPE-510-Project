from pathlib import Path

import joblib


def save_model(
    model,
    scaler,
    feature_names,
    metrics,
    output_path: Path,
) -> None:
    model_bundle = {
        "model": model,
        "scaler": scaler,
        "feature_names": feature_names,
        "metrics": metrics,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(model_bundle, output_path)

    print(f"Model saved to: {output_path}")
