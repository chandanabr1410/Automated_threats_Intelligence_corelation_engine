"""
Helper utilities to prepare chart data.
Used for future visualizations (trend charts, top threats, etc.)
"""


def prepare_top_indicators(indicators: list):
    """
    Sort by highest score and take the top 10.

    Input example:
        [("8.8.8.8", 0.92), ("malware.com", 0.80)]
    """
    indicators = sorted(indicators, key=lambda x: x[1], reverse=True)
    return indicators[:10]
