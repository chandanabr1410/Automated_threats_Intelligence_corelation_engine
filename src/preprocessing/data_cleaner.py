"""
Data cleaning utilities.
Handles deduplication, filtering, and basic normalization of dictionaries/lists.
"""

import json


def dedupe(records: list):
    """
    Remove duplicate dict entries from a list.
    Records must be JSON-serializable.
    """
    seen = set()
    unique = []

    for record in records:
        key = json.dumps(record, sort_keys=True)
        if key not in seen:
            seen.add(key)
            unique.append(record)

    return unique
