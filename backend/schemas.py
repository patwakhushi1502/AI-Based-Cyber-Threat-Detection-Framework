from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


# ==========================================================
# Prediction Request
# ==========================================================

class PredictionRequest(BaseModel):
    """
    Request schema for prediction.
    """

    features: list[float]


# ==========================================================
# Prediction Response
# ==========================================================

class PredictionResponse(BaseModel):
    """
    Response returned after prediction.
    """

    attack_type: str

    prediction: str

    confidence: float

    risk_level: str

    recommendation: str


# ==========================================================
# Prediction History
# ==========================================================

class PredictionHistorySchema(BaseModel):

    id: int

    filename: Optional[str]

    attack_type: str

    prediction: str

    confidence: float

    risk_level: str

    recommendation: Optional[str]

    source: str

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )