"""
Clustering engine using a pre-trained KMeans model.
If the model is unavailable, the engine safely falls back.
"""

import joblib
from config.model_config import MODEL_SELECTION

KMEANS_PATH = MODEL_SELECTION["clustering"]["kmeans_path"]


class ClusteringEngine:
    def __init__(self, model_path: str = KMEANS_PATH):
        """Load pre-trained model from /models folder."""
        try:
            self.model = joblib.load(model_path)
        except Exception:
            self.model = None  # fallback mode

    def predict(self, vectors):
        """
        Predict cluster for given embedding vectors.
        Returns -1 for all vectors if model unavailable.
        """
        if self.model is None:
            return [-1] * len(vectors)
        return self.model.predict(vectors)
