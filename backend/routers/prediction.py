from fastapi import APIRouter, HTTPException

from services.prediction_service import PredictionService

router = APIRouter(
    prefix="/prediction",
    tags=["Prediction"]
)

prediction_service = PredictionService()


@router.post("/single")
def single_prediction(data: dict):

    try:

        features = data.get("features")

        result = prediction_service.predict_record(
            features
        )

        return result

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )