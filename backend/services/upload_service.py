import pandas as pd
from pathlib import Path

from preprocessing import DataPreprocessor
from logger import log_info, log_error


class UploadService:

    def __init__(self):

        self.preprocessor = DataPreprocessor()

    # =====================================================
    # READ CSV
    # =====================================================

    def read_csv(self, file_path):

        try:

            df = pd.read_csv(file_path)

            log_info(
                f"CSV Loaded Successfully : {Path(file_path).name}"
            )

            return df

        except Exception as error:

            log_error(error)

            raise error

    # =====================================================
    # COMPLETE PIPELINE
    # =====================================================

    def process_csv(
        self,
        file_path,
        expected_features=None
    ):

        dataframe = self.read_csv(file_path)

        cleaned_dataframe = self.preprocessor.clean_data(
            dataframe
        )

        if expected_features is not None:

            self.preprocessor.validate_features(
                cleaned_dataframe,
                expected_features
            )

        report = self.preprocessor.summary()

        return {

            "data": cleaned_dataframe,

            "report": report

        }