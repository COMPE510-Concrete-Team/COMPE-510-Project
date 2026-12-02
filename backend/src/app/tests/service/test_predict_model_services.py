import math

from app.services.predict_model import model_service


def test_model_service_predicts_concrete_strength() -> None:
    input_data = {
        "cement": 540.0,
        "blast_furnace_slag": 0.0,
        "fly_ash": 0.0,
        "water": 162.0,
        "superplasticizer": 2.5,
        "coarse_aggregate": 1040.0,
        "fine_aggregate": 676.0,
        "age": 28,
    }
    prediction = model_service.predict(input_data)

    assert isinstance(prediction, float)
    assert math.isfinite(prediction)
    assert prediction >= 0


def test_gradient_boosting_predicts_concrete_strength() -> None:
    input_data = {
        "cement": 540.0,
        "blast_furnace_slag": 0.0,
        "fly_ash": 0.0,
        "water": 162.0,
        "superplasticizer": 2.5,
        "coarse_aggregate": 1040.0,
        "fine_aggregate": 676.0,
        "age": 28,
    }
    prediction = model_service.predict(input_data, model_name="gradient_boosting")

    assert isinstance(prediction, float)
    assert math.isfinite(prediction)
    assert prediction >= 0
