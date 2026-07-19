import re
import numpy as np
import pandas as pd


class DataPreprocessor:
    """
    Enterprise Data Preprocessing Engine
    Version : 3.0
    """

    # Common target column names
    TARGET_COLUMNS = [
        "label",
        "attack",
        "attack_type",
        "class",
        "target",
        "result",
        "outcome"
    ]

    def __init__(self):

        self.report = {}

        self.target_column = None

    # =====================================================
    # STANDARDIZE COLUMN NAMES
    # =====================================================

    def standardize_columns(
        self,
        dataframe: pd.DataFrame
    ):

        df = dataframe.copy()

        columns = []

        for column in df.columns:

            column = column.strip()

            column = column.lower()

            column = column.replace(" ", "_")

            column = column.replace("-", "_")

            column = re.sub(
                "_+",
                "_",
                column
            )

            columns.append(column)

        df.columns = columns

        return df

    # =====================================================
    # DETECT TARGET COLUMN
    # =====================================================

    def detect_target_column(
        self,
        dataframe: pd.DataFrame
    ):

        for column in dataframe.columns:

            if column.lower() in self.TARGET_COLUMNS:

                self.target_column = column

                return column

        return None

    # =====================================================
    # CONVERT DATA TYPES
    # =====================================================

    def convert_data_types(
        self,
        dataframe: pd.DataFrame
    ):

        df = dataframe.copy()

        for column in df.columns:

            if df[column].dtype == object:

                try:

                    df[column] = pd.to_numeric(
                        df[column]
                    )

                except Exception:

                    pass

        return df
    

    # =====================================================
    # HANDLE MISSING VALUES
    # =====================================================

    def handle_missing_values(
        self,
        dataframe: pd.DataFrame
    ):

        df = dataframe.copy()

        missing_values = int(df.isnull().sum().sum())

        self.report["missing_values"] = missing_values

        numeric_columns = df.select_dtypes(include=[np.number]).columns

        categorical_columns = df.select_dtypes(
            exclude=[np.number]
        ).columns

        # Fill numeric values with median
        for column in numeric_columns:

            df[column] = df[column].fillna(
                df[column].median()
            )

        # Fill categorical values with Unknown
        for column in categorical_columns:

            df[column] = df[column].fillna("Unknown")

        return df

    # =====================================================
    # REMOVE DUPLICATES
    # =====================================================

    def remove_duplicates(
        self,
        dataframe: pd.DataFrame
    ):

        df = dataframe.copy()

        duplicates = int(df.duplicated().sum())

        self.report["duplicates_removed"] = duplicates

        df = df.drop_duplicates()

        return df

    # =====================================================
    # HANDLE INFINITE VALUES
    # =====================================================

    def handle_infinite_values(
        self,
        dataframe: pd.DataFrame
    ):

        df = dataframe.copy()

        numeric_df = df.select_dtypes(include=[np.number])

        infinite = int(
            np.isinf(numeric_df).sum().sum()
        )

        self.report["infinite_values"] = infinite

        df.replace(
            [np.inf, -np.inf],
            np.nan,
            inplace=True
        )

        return df

    # =====================================================
    # DETECT OUTLIERS (IQR)
    # =====================================================

    def detect_outliers(
        self,
        dataframe: pd.DataFrame
    ):

        df = dataframe.copy()

        outliers = 0

        numeric_columns = df.select_dtypes(
            include=[np.number]
        ).columns

        for column in numeric_columns:

            q1 = df[column].quantile(0.25)

            q3 = df[column].quantile(0.75)

            iqr = q3 - q1

            lower = q1 - 1.5 * iqr

            upper = q3 + 1.5 * iqr

            count = (
                (df[column] < lower)
                |
                (df[column] > upper)
            ).sum()

            outliers += int(count)

        self.report["outliers_detected"] = outliers

        return df

    # =====================================================
    # MEMORY OPTIMIZATION
    # =====================================================

    def optimize_memory(
        self,
        dataframe: pd.DataFrame
    ):

        df = dataframe.copy()

        before = df.memory_usage(
            deep=True
        ).sum() / 1024 ** 2

        for column in df.select_dtypes(
            include=["int"]
        ).columns:

            df[column] = pd.to_numeric(
                df[column],
                downcast="integer"
            )

        for column in df.select_dtypes(
            include=["float"]
        ).columns:

            df[column] = pd.to_numeric(
                df[column],
                downcast="float"
            )

        after = df.memory_usage(
            deep=True
        ).sum() / 1024 ** 2

        self.report["memory_before_mb"] = round(before, 2)

        self.report["memory_after_mb"] = round(after, 2)

        return df
    

    # =====================================================
    # DATASET STATISTICS
    # =====================================================

    def dataset_statistics(
        self,
        dataframe: pd.DataFrame
    ):

        df = dataframe.copy()

        self.report["original_rows"] = len(df)
        self.report["original_columns"] = len(df.columns)

        self.report["numeric_columns"] = len(
            df.select_dtypes(include=[np.number]).columns
        )

        self.report["categorical_columns"] = len(
            df.select_dtypes(exclude=[np.number]).columns
        )

        self.report["target_column"] = self.target_column

        return self.report

    # =====================================================
    # FEATURE VALIDATION
    # =====================================================

    def validate_features(
        self,
        dataframe: pd.DataFrame,
        expected_features: int = None
    ):

        if expected_features is None:
            return True

        if dataframe.shape[1] != expected_features:

            raise ValueError(
                f"Expected {expected_features} features "
                f"but received {dataframe.shape[1]}"
            )

        return True

    # =====================================================
    # COMPLETE PIPELINE
    # =====================================================

    def clean_data(
        self,
        dataframe: pd.DataFrame
    ):

        df = dataframe.copy()

        # Standardize Columns
        df = self.standardize_columns(df)

        # Detect Target Column
        self.detect_target_column(df)

        # Convert Data Types
        df = self.convert_data_types(df)

        # Remove Duplicates
        df = self.remove_duplicates(df)

        # Handle Infinite Values
        df = self.handle_infinite_values(df)

        # Handle Missing Values
        df = self.handle_missing_values(df)

        # Detect Outliers
        self.detect_outliers(df)

        # Optimize Memory
        df = self.optimize_memory(df)

        # Statistics
        self.dataset_statistics(df)

        self.report["clean_rows"] = len(df)
        self.report["clean_columns"] = len(df.columns)

        return df

    # =====================================================
    # HEALTH SCORE
    # =====================================================

    def health_score(self):

        score = 100.0

        score -= self.report.get(
            "duplicates_removed", 0
        ) * 0.10

        score -= self.report.get(
            "missing_values", 0
        ) * 0.05

        score -= self.report.get(
            "infinite_values", 0
        ) * 0.05

        score -= self.report.get(
            "outliers_detected", 0
        ) * 0.01

        return round(max(score, 0), 2)

    # =====================================================
    # SUMMARY
    # =====================================================

    def summary(self):

        report = self.report.copy()

        report["health_score"] = self.health_score()

        return report