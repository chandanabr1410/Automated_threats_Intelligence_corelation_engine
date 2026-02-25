"""
Authentication utilities.
In production, replace with JWT (PyJWT) and proper secret key management.
"""


def verify_token(token: str):
    """
    Very simple token check.
    Replace with robust JWT-based verification.

    Returns:
        dict → user info if token is valid
        None → invalid token
    """
    # Demo behavior:
    if token == "secrettoken":
        return {
            "user": "admin",
            "roles": ["admin"]
        }

    return None
