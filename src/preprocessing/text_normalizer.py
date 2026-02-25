"""
Basic text normalization for NLP modules.
"""

import re


def normalize_text(text: str) -> str:
    """
    Convert text to lowercase,
    remove special characters,
    collapse whitespace.
    """
    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"[^a-z0-9\s\.-]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text
