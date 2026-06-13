"""
Authentication module - JWT-based user authentication.
In production, integrate with your enterprise SSO/LDAP.
"""
from pydantic import BaseModel
from typing import Optional


class User(BaseModel):
    user_id: str
    username: str
    role: str
    department: str
    email: Optional[str] = None


# Simulated user store - in production this connects to LDAP/Active Directory
MOCK_USERS = {
    "user_001": User(user_id="user_001", username="alice", role="admin", department="IT", email="alice@enterprise.com"),
    "user_002": User(user_id="user_002", username="bob", role="finance", department="Finance", email="bob@enterprise.com"),
    "user_003": User(user_id="user_003", username="carol", role="hr", department="HR", email="carol@enterprise.com"),
    "user_004": User(user_id="user_004", username="dave", role="developer", department="Engineering", email="dave@enterprise.com"),
    "user_005": User(user_id="user_005", username="eve", role="auditor", department="Compliance", email="eve@enterprise.com"),
    "user_006": User(user_id="user_006", username="frank", role="intern", department="Engineering", email="frank@enterprise.com"),
}


def get_current_user(user_id: str) -> Optional[User]:
    """Retrieve user from store. In production, validate JWT token here."""
    return MOCK_USERS.get(user_id)