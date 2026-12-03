from pydantic import BaseModel, Field
from typing import Literal


class ConcretePrediction(BaseModel):
    predicted_strength_mpa: float = Field(ge=0)


class ConcreteInput(BaseModel):
    """Input values required for concrete-strength prediction."""

    cement: float = Field(ge=0)
    blast_furnace_slag: float = Field(ge=0)
    fly_ash: float = Field(ge=0)
    water: float = Field(ge=0)
    superplasticizer: float = Field(ge=0)
    coarse_aggregate: float = Field(ge=0)
    fine_aggregate: float = Field(ge=0)
    age: int = Field(gt=0)


class PredictionRequest(ConcreteInput):
    model: Literal["knn", "linear_regression", "gradient_boosting", "gpr"] = "knn"
