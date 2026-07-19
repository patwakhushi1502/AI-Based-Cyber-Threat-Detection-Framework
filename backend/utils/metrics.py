from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


class MetricsEngine:

    def evaluate(
        self,
        y_true,
        y_pred
    ):

        return {

            "accuracy": round(
                accuracy_score(
                    y_true,
                    y_pred
                ) * 100,
                2
            ),

            "precision": round(
                precision_score(
                    y_true,
                    y_pred,
                    average="weighted",
                    zero_division=0
                ) * 100,
                2
            ),

            "recall": round(
                recall_score(
                    y_true,
                    y_pred,
                    average="weighted",
                    zero_division=0
                ) * 100,
                2
            ),

            "f1_score": round(
                f1_score(
                    y_true,
                    y_pred,
                    average="weighted",
                    zero_division=0
                ) * 100,
                2
            ),

            "confusion_matrix":
                confusion_matrix(
                    y_true,
                    y_pred
                ).tolist(),

            "classification_report":
                classification_report(
                    y_true,
                    y_pred,
                    zero_division=0,
                    output_dict=True
                )

        }