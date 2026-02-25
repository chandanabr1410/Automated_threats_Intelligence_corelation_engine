"""
Webhook alert delivery module.
Posts alerts to any webhook endpoint (Slack, Teams, Discord, custom APIs).
"""

import requests


def post_webhook(url: str, payload: dict):
    """
    Send payload as JSON to the given webhook.
    Prints failures instead of raising exceptions.
    """
    try:
        resp = requests.post(url, json=payload, timeout=5)
        print(f"[WEBHOOK] Status: {resp.status_code}")
        return resp.status_code
    except Exception as exc:
        print(f"[WEBHOOK] Error: {exc}")
        return None
