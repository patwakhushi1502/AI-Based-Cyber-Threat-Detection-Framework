import pandas as pd

from predictor import CyberThreatPredictor
from logger import log_info


class PredictionService:

    def __init__(self):

        self.predictor = CyberThreatPredictor()

    # =====================================================
    # SINGLE RECORD
    # =====================================================

    def predict_record(self, features):

        return self.predictor.predict(features)

    # =====================================================
    # COMPLETE DATASET
    # =====================================================

    def predict_dataset(self, dataframe: pd.DataFrame):

        results = []

        total_rows = len(dataframe)

        for index, row in dataframe.iterrows():

            prediction = self.predictor.predict(row.tolist())

            results.append(prediction)

            if (index + 1) % 1000 == 0:

                log_info(
                    f"Processed {index + 1}/{total_rows} records"
                )

        output = dataframe.copy()

        output["Attack_Type"] = [
            item["attack_type"] for item in results
        ]

        output["Confidence"] = [
            item["confidence"] for item in results
        ]

        output["Risk_Level"] = [
            item["risk_level"] for item in results
        ]

        output["Recommendation"] = [
            item["recommendation"] for item in results
        ]

        log_info("Dataset Prediction Completed Successfully")

        return output