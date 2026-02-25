"""
Convert raw API/crawler/log entries into a unified ATICE internal schema.
"""

def to_internal_schema(record: dict):
    """
    Convert a single indicator record to unified ATICE schema.

    Output keys:
    - type: "ip" | "domain" | "url" | "hash" | ...
    - value: the indicator content
    - source: data origin (API name, crawler, logs)
    - timestamp: optional
    """

    return {
        "type": record.get("type", "unknown"),
        "value": record.get("value"),
        "source": record.get("source", "unknown"),
        "timestamp": record.get("timestamp"),
    }
