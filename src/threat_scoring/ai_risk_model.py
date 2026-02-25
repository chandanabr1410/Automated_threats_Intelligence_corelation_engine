"""
AI Risk Model
Combines:
- NLP similarity scores (correlation)
- Anomaly detection score
- CVSS score
into a unified numeric threat score.
"""


def compute_combined_risk(correlation_score: float,
                          anomaly_score: float,
                          cvss_score: float) -> float:
    """
    Weighted threat scoring model.

    Final Score:
        50% correlation score
        30% anomaly score
        20% normalized CVSS score
    """

    cvss_normalized = cvss_score / 10.0  # map 0–10 → 0–1

    final_score = (
        0.5 * correlation_score +
        0.3 * anomaly_score +
        0.2 * cvss_normalized
    )

    return float(final_score)
