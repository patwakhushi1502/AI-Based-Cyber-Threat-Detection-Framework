from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import DateTime

from datetime import datetime

from database import Base


class PredictionHistory(Base):
    """
    Stores every prediction made by the AI engine.
    """

    __tablename__ = "prediction_history"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(String(255), nullable=True)

    attack_type = Column(String(100), nullable=False)

    prediction = Column(String(100), nullable=False)

    confidence = Column(Float, nullable=False)

    risk_level = Column(String(50), nullable=False)

    recommendation = Column(String(2000), nullable=True)

    source = Column(
        String(50),
        default="CSV"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )