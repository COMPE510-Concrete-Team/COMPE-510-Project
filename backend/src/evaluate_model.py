import nmpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def evaluate_model(model, X_test_scaled, y_test) -> tuple[np.ndarray, dict[str, float]]:
    """Evaluate a trained regression model."""

    predictions = model.predict(X_test_scaled)

    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = np.squrt(mse)
    r2 = r2_score(y_test, predictions)

    metrics = {"MAE": mae, "RMSE": rmse, "R2": r2}

    print("\nModel evaluation:")
    print(f"MAE: {mae:.4f} MPa")
    print(f"RMSE: {rmse:.4f} MPa")
    print(f"R2: {r2:.4f}")

    return predictions, metrics


if __name__ == "__main__":
    evaluate_model()
