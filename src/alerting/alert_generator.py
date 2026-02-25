"""
Alert generator module.
Creates alert objects based on indicator risk scores.
"""


def create_alert(indicator: str, score: float) -> dict:
    """
    Generate a standardized alert structure.

    Example:
        {
            "indicator": "8.8.8.8",
            "score": 0.86,
            "severity": "high",
            "action": "investigate"
        }
    """

    if score >= 0.8:
        severity = "high"
    elif score >= 0.5:
        severity = "medium"
    else:
        severity = "low"

    return {
        "indicator": indicator,
        "score": score,
        "severity": severity,
        "action": "investigate" if score >= 0.5 else "monitor",
    }
