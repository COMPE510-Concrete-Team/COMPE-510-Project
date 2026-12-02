from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.routes.predict_model import router


app = FastAPI()
app.include_router(router)

client = TestClient(app)


def test_predict_concrete_strength_route() -> None:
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

    response = client.post("/predict/concrete", json=input_data)

    assert response.status_code == 200

    response_data = response.json()

    assert "predicted_strength_mpa" in response_data
    assert isinstance(response_data["predicted_strength_mpa"], float)
    assert response_data["predicted_strength_mpa"] >= 0


def test_predict_with_gradient_boosting_route() -> None:
    input_data = {
        "model": "gradient_boosting",
        "cement": 540.0,
        "blast_furnace_slag": 0.0,
        "fly_ash": 0.0,
        "water": 162.0,
        "superplasticizer": 2.5,
        "coarse_aggregate": 1040.0,
        "fine_aggregate": 676.0,
        "age": 28,
    }

    response = client.post("/predict/concrete", json=input_data)

    assert response.status_code == 200

    response_data = response.json()

    assert "predicted_strength_mpa" in response_data
    assert isinstance(response_data["predicted_strength_mpa"], float)
    assert response_data["predicted_strength_mpa"] >= 0
