from fastapi import APIRouter, Request

from schemas import PredictionInput
from services.ml import predict_marks


router = APIRouter()


@router.post("/predict")
def predict(data: PredictionInput, request: Request):

    model = request.app.state.ml_model

    result = predict_marks(model, data)

    return {
        "predicted_marks": result,
        "model_version": "1.0.0"
    }