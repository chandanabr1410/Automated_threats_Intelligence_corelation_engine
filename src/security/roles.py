"""
Role-Based Access Control (RBAC)
"""

ROLES = {
    "admin": ["read", "write", "manage"],
    "analyst": ["read", "investigate"],
    "viewer": ["read"]
}


def has_permission(role: str, permission: str) -> bool:
    """
    Check whether a role has the requested permission.
    """
    return permission in ROLES.get(role, [])
