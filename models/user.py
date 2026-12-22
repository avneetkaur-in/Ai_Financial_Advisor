"""
==========================================================
AI Financial Advisor
User Model
==========================================================
Handles:
    • User Registration
    • User Login
    • User Profile
==========================================================
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class User:
    """
    User Model
    """

    user_id: int = None

    full_name: str = ""

    email: str = ""

    phone: str = ""

    password_hash: str = ""

    created_at: datetime = None

    account_status: str = "ACTIVE"

    # ------------------------------------------
    # Convert Object -> Dictionary
    # ------------------------------------------

    def to_dict(self):

        return {
            "user_id": self.user_id,
            "full_name": self.full_name,
            "email": self.email,
            "phone": self.phone,
            "password_hash": self.password_hash,
            "created_at": self.created_at,
            "account_status": self.account_status
        }

    # ------------------------------------------
    # Create Object From Dictionary
    # ------------------------------------------

    @classmethod
    def from_dict(cls, data):

        return cls(
            user_id=data.get("user_id"),
            full_name=data.get("full_name"),
            email=data.get("email"),
            phone=data.get("phone"),
            password_hash=data.get("password_hash"),
            created_at=data.get("created_at"),
            account_status=data.get("account_status", "ACTIVE")
        )

    # ------------------------------------------
    # String Representation
    # ------------------------------------------

    def __repr__(self):

        return (
            f"User("
            f"user_id={self.user_id}, "
            f"full_name='{self.full_name}', "
            f"email='{self.email}', "
            f"phone='{self.phone}', "
            f"status='{self.account_status}')"
        )