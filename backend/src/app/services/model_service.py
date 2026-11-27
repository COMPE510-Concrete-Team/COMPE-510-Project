from collections.abc import Mapping

import joblib
import pandas as pd

from app.core.settings import settings


class ModelService:
    """Load the trained model and make predictions."""

    def __init__(self) -> None:
        model_bundle = joblib.load(settings.model_file)

        self.model = model_bundle["model"]
        self.scaler = model_bundle["scaler"]
        self.feature_names = model_bundle["feature_names"]

    def predict(self, input_data: Mapping[str, float]) -> float:
        """Predict concrete compressive strength."""

        input_frame = pd.DataFrame(
            [input_data],
            columns=self.feature_names
        )

        input_scaled = self.scaler.transform(input_frame)

        prediction = self.model.predict(input_scaled)[0]

        return float(prediction)


model_service = ModelService()