import math

from app.services.model_service import model_service


def test_model_service_predicts_concrete_strength() -> None:
    input_data = {
        "Cement (component 1)(kg in a m^3 mixture)": 540.0,
        "Blast Furnace Slag (component 2)(kg in a m^3 mixture)": 0.0,
        "Fly Ash (component 3)(kg in a m^3 mixture)": 0.0,
        "Water  (component 4)(kg in a m^3 mixture)": 162.0,
        "Superplasticizer (component 5)(kg in a m^3 mixture)": 2.5,
        "Coarse Aggregate  (component 6)(kg in a m^3 mixture)": 1040.0,
        "Fine Aggregate (component 7)(kg in a m^3 mixture)": 676.0,
        "Age (day)": 28,
    }

    prediction = model_service.predict(input_data)

    assert isinstance(prediction, float)
    assert math.isfinite(prediction)
    assert prediction >= 0