from fastapi import APIRouter

from app.schemas.concrete import ConcreteInput, ConcretePrediction
from app.services.predict_model import model_service


router = APIRouter(
    prefix="/predict",
    tags=["Prediction"],
)


@router.post(
    "/concrete",
    response_model=ConcretePrediction,
)
def predict_concrete_strength(
    input_data: ConcreteInput,
) -> ConcretePrediction:
    prediction = model_service.predict(input_data.model_dump())

    return ConcretePrediction(
        predicted_strength_mpa=prediction,
    )