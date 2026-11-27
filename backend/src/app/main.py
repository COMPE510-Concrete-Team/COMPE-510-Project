from fastapi import FastAPI

from app.routes.predict_model import router as predict_router


app = FastAPI(
    title="Concrete Strength Prediction API",
    description="Predicts concrete compressive strength using a trained KNN regression model.",
    version="1.0.0",
)

app.include_router(predict_router)