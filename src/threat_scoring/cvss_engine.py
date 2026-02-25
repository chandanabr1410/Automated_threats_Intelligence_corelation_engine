"""
CVSS Engine - simplified severity scoring model.
You can extend this with official CVSS v3.1 formulas later.
"""


def compute_cvss_score(base_score: float, exploitability: float, impact: float) -> float:
    """
    Compute a simplified version of a CVSS-like score.

    Formula:
        final = base_score * (1 + exploitability) * (1 + impact)

    Values are capped at 10.0 (max severity).
    """
    score = base_score * (1 + exploitability) * (1 + impact)
    return min(10.0, score)
