from fastapi import APIRouter

from app.schemas.concrete import ConcretePrediction
from app.services.predict_model import model_service
from app.schemas.concrete import PredictionRequest

router = APIRouter(
    prefix="/predict",
    tags=["Prediction"],
)


@router.post(
    "/concrete",
    response_model=ConcretePrediction,
)
def predict_concrete_strength(
    input_data: PredictionRequest,
) -> ConcretePrediction:
    model_name = input_data.model

    ingredient_data = input_data.model_dump(
        exclude={"model"},
    )

    prediction = model_service.predict(
        ingredient_data,
        model_name=model_name,
    )

    return ConcretePrediction(
        predicted_strength_mpa=prediction,
    )
