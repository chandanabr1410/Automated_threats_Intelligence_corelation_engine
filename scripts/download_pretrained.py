"""
Download pre-trained models required by ATICE.
SpaCy and SentenceTransformers download automatically on first use.

Run:
    python scripts/download_pretrained.py
"""

import os
from pathlib import Path
import subprocess

MODELS_DIR = Path("models")


def download_spacy_model():
    print("[+] Downloading spaCy model: en_core_web_sm...")
    subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])


def ensure_directories():
    (MODELS_DIR / "nlp").mkdir(parents=True, exist_ok=True)
    (MODELS_DIR / "clustering").mkdir(exist_ok=True)
    (MODELS_DIR / "anomaly").mkdir(exist_ok=True)
    (MODELS_DIR / "embeddings").mkdir(exist_ok=True)


if __name__ == "__main__":
    ensure_directories()

    # Download spaCy model (Optional)
    download_spacy_model()

    print("[✓] Model setup complete.")
