"""
config/model_config.py

Centralized model configuration (paths or model names).
Edit to point to local model files or remote model identifiers.
"""

MODEL_SELECTION = {
    "nlp": {
        # spaCy model name (if using spacy.load) or local path under models/nlp/
        "spacy_model": "en_core_web_sm",
        # sentence-transformer model id (will be downloaded by sentence-transformers if missing)
        "sentence_transformer": "sentence-transformers/all-MiniLM-L6-v2",
    },
    "clustering": {
        # Path relative to repository root (change if you store models elsewhere)
        "kmeans_path": "models/clustering/kmeans_model.pkl",
    },
    "anomaly": {
        "isolation_forest_path": "models/anomaly/isolation_forest.pkl",
    },
}
