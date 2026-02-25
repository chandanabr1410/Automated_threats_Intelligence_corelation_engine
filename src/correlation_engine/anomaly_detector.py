"""
Anomaly detection engine using a pre-trained Isolation Forest model.
"""

import joblib
from config.model_config import MODEL_SELECTION

IFOREST_PATH = MODEL_SELECTION["anomaly"]["isolation_forest_path"]


class AnomalyDetector:
    def __init__(self, path: str = IFOREST_PATH):
        """Load isolation forest or fallback."""
        try:
            self.model = joblib.load(path)
        except Exception:
            self.model = None

    def predict(self, vectors):
        """
        Return anomaly predictions.
        -1 = anomaly
         1 = normal
        If model missing → return all zeros.
        """
        if self.model is None:
            return [0] * len(vectors)

        return self.model.predict(vectors)
