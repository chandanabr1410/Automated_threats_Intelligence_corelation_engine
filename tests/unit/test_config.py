"""
Validate model_config structure to ensure required keys exist.
"""

from config import model_config


def test_model_config_keys():
    assert "nlp" in model_config.MODEL_SELECTION
    assert "clustering" in model_config.MODEL_SELECTION
    assert "anomaly" in model_config.MODEL_SELECTION
