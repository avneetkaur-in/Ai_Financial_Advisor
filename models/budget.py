"""
==========================================================
AI Financial Advisor
Budget Model
==========================================================
"""

from dataclasses import dataclass
@dataclass
class Budget:
    """
    Budget Model
    """

    budget_id: int = None

    user_id: int = None

    category: str = ""

    monthly_limit: float = 0.0

    month: str = ""

    year: int = 0

    def to_dict(self):

        return {

            "budget_id": self.budget_id,

            "user_id": self.user_id,

            "category": self.category,

            "monthly_limit": self.monthly_limit,

            "month": self.month,

            "year": self.year

        }

    @classmethod
    def from_dict(cls, data):

        return cls(

            budget_id=data.get("budget_id"),

            user_id=data.get("user_id"),

            category=data.get("category"),

            monthly_limit=data.get("monthly_limit"),

            month=data.get("month"),

            year=data.get("year")

        )

    def __repr__(self):

        return (

            f"Budget("
            f"budget_id={self.budget_id}, "
            f"user_id={self.user_id}, "
            f"category='{self.category}', "
            f"monthly_limit={self.monthly_limit}, "
            f"month='{self.month}', "
            f"year={self.year})"

        )