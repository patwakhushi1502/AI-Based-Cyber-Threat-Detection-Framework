from routers.upload import router as upload_router
from routers.prediction import router as prediction_router
from fastapi import FastAPI, HTTPException
from sqlalchemy.orm import Session
import pandas as pd

from database import Base, engine
from predictor import CyberThreatPredictor
from preprocessing import DataPreprocessor
from models import PredictionHistory

# =====================================================
# CREATE DATABASE TABLES
# =====================================================

Base.metadata.create_all(bind=engine)

# =====================================================
# FASTAPI APP
# =====================================================

app = FastAPI(
    title="AI-Based Cyber Threat Detection Framework",
    version="2.0.0",
    description="Enterprise AI-powered Cyber Threat Detection System"
)

# =====================================================
# LOAD MODEL
# =====================================================

predictor = CyberThreatPredictor()

preprocessor = DataPreprocessor()

# =====================================================
# HOME
# =====================================================

@app.get("/")
def home():

    return {

        "message": "AI-Based Cyber Threat Detection Framework",

        "status": "Running",

        "version": "2.0.0"

    }

# =====================================================
# MODEL STATUS
# =====================================================

@app.get("/model-status")
def model_status():

    return {

        "model_loaded": predictor.model is not None

    }

# =====================================================
# SINGLE PREDICTION
# =====================================================

@app.post("/predict")
def predict(data: dict):

    try:

        features = data.get("features")

        if features is None:

            raise HTTPException(
                status_code=400,
                detail="Features not found."
            )

        result = predictor.predict(features)

        return result

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

# =====================================================
# CSV PREDICTION
# =====================================================

@app.post("/predict-file")
def predict_file():

    return {

        "message":
        "CSV Prediction Module will be implemented in Phase-2."

    }

app.include_router(upload_router)

app.include_router(prediction_router)