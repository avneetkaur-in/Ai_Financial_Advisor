"""
==========================================================
AI Financial Advisor
Security Utilities
==========================================================

Handles:
• Password Hashing
• Password Verification
==========================================================
"""

from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash


class Security:

    @staticmethod
    def hash_password(password: str) -> str:
        """
        Generate secure password hash.
        """

        return generate_password_hash(
            password,
            method="pbkdf2:sha256",
            salt_length=16
        )

    @staticmethod
    def verify_password(password: str, password_hash: str) -> bool:
        """
        Verify password against stored hash.
        """

        return check_password_hash(
            password_hash,
            password
        )