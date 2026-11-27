from collections.abc import Mapping

import joblib
import pandas as pd

from app.core.settings import settings

# Translate user input keys to what schema expected
API_TO_MODEL_COLUMNS = {
    "cement": "Cement (component 1)(kg in a m^3 mixture)",
    "blast_furnace_slag": "Blast Furnace Slag (component 2)(kg in a m^3 mixture)",
    "fly_ash": "Fly Ash (component 3)(kg in a m^3 mixture)",
    "water": "Water  (component 4)(kg in a m^3 mixture)",
    "superplasticizer": "Superplasticizer (component 5)(kg in a m^3 mixture)",
    "coarse_aggregate": "Coarse Aggregate  (component 6)(kg in a m^3 mixture)",
    "fine_aggregate": "Fine Aggregate (component 7)(kg in a m^3 mixture)",
    "age": "Age (day)",
}


class ModelService:
    def __init__(self) -> None:
        model_bundle = joblib.load(settings.model_file)

        self.model = model_bundle["model"]
        self.scaler = model_bundle["scaler"]
        self.feature_names = model_bundle["feature_names"]

    def predict(self, input_data: Mapping[str, float]) -> float:
        model_input = {
            API_TO_MODEL_COLUMNS[key]: value
            for key, value in input_data.items()
        }

        input_frame = pd.DataFrame(
            [model_input],
            columns=self.feature_names,
        )

        input_scaled = self.scaler.transform(input_frame)
        prediction = self.model.predict(input_scaled)[0]

        return float(prediction)


model_service = ModelService()