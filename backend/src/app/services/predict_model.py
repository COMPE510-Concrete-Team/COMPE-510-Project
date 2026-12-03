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
        model_paths = {
            "knn": settings.model_file,
            "linear_regression": settings.linear_model_file,
            "gradient_boosting": settings.gradient_boosting_model_file,
            "gpr": settings.gpr_model_file,
        }

        self.models = {}
        self.scalers = {}
        self.feature_names = {}

        for model_name, model_path in model_paths.items():
            model_bundle = joblib.load(model_path)

            self.models[model_name] = model_bundle["model"]
            self.scalers[model_name] = model_bundle["scaler"]
            self.feature_names[model_name] = model_bundle["feature_names"]

    def predict(
        self,
        input_data: Mapping[str, float],
        model_name: str = "knn",
    ) -> float:
        if model_name not in self.models:
            raise ValueError(f"Unsupported model: {model_name}")

        model_input = {
            API_TO_MODEL_COLUMNS[key]: value for key, value in input_data.items()
        }

        input_frame = pd.DataFrame(
            [model_input],
            columns=self.feature_names[model_name],
        )

        input_scaled = self.scalers[model_name].transform(input_frame)
        prediction = self.models[model_name].predict(input_scaled)[0]

        return float(prediction)


model_service = ModelService()
