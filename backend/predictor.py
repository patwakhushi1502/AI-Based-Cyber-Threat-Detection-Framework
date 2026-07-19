import numpy as np
import joblib
from pathlib import Path

from config import MODEL_PATH
from logger import log_info, log_error


class CyberThreatPredictor:
    """
    Enterprise AI Prediction Engine
    """

    def __init__(self):

        self.model = None

        self.load_model()

    # =====================================================
    # LOAD MODEL
    # =====================================================

    def load_model(self):

        try:

            self.model = joblib.load(MODEL_PATH)

            log_info("AI Model Loaded Successfully")

        except Exception as error:

            log_error(f"Model Loading Failed : {error}")

            raise error

    # =====================================================
    # PREDICTION
    # =====================================================

    def predict(self, features):

        try:

            features = np.array(features).reshape(1, -1)

            prediction = self.model.predict(features)[0]

            # Probability

            if hasattr(self.model, "predict_proba"):

                probability = self.model.predict_proba(features)

                confidence = round(
                    float(np.max(probability)) * 100,
                    2
                )

            else:

                confidence = 100.0

            risk = self.risk_level(confidence)

            recommendation = self.generate_recommendation(
                prediction,
                risk
            )

            log_info("Prediction Completed Successfully")

            return {

                "attack_type": str(prediction),

                "prediction": str(prediction),

                "confidence": confidence,

                "risk_level": risk,

                "recommendation": recommendation

            }

        except Exception as error:

            log_error(f"Prediction Failed : {error}")

            raise error

    # =====================================================
    # RISK LEVEL
    # =====================================================

    def risk_level(self, confidence):

        if confidence >= 95:

            return "Critical"

        elif confidence >= 85:

            return "High"

        elif confidence >= 70:

            return "Medium"

        else:

            return "Low"

    # =====================================================
    # NLP RECOMMENDATION
    # =====================================================

    def generate_recommendation(
        self,
        attack,
        risk
    ):

        if attack == "BENIGN":

            return (
                "No cyber threat detected. "
                "Continue regular monitoring and keep "
                "security systems updated."
            )

        return (
            f"Potential cyber threat detected ({attack}). "
            f"Risk Level: {risk}. "
            "Immediately inspect the affected host, "
            "verify firewall rules, isolate suspicious traffic, "
            "review system logs, and perform a complete security scan."
        )