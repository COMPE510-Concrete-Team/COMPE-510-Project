from fastapi import APIRouter

from app.schemas.concrete import ConcreteInput
from app.services.predict_model import model_service


router = APIRouter(
    prefix="/predict",
    tags=["Prediction"],
)


@router.post("/concrete")
def predict_concrete_strength(input_data: ConcreteInput) -> dict[str, float]:
    prediction = model_service.predict(input_data.model_dump())

    return {
        "predicted_strength_mpa": prediction,
    }