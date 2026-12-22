"""
==========================================================
AI Financial Advisor
Income Model
==========================================================
"""

from dataclasses import dataclass
from datetime import date


@dataclass
class Income:
    """
    Income Model
    """

    income_id: int = None

    user_id: int = None

    source: str = ""

    amount: float = 0.0

    income_date: date = None

    description: str = ""

    # ------------------------------------------
    # Convert Object -> Dictionary
    # ------------------------------------------

    def to_dict(self):

        return {

            "income_id": self.income_id,

            "user_id": self.user_id,

            "source": self.source,

            "amount": self.amount,

            "income_date": self.income_date,

            "description": self.description

        }

    # ------------------------------------------
    # Dictionary -> Object
    # ------------------------------------------

    @classmethod
    def from_dict(cls, data):

        return cls(

            income_id=data.get("income_id"),

            user_id=data.get("user_id"),

            source=data.get("source"),

            amount=data.get("amount"),

            income_date=data.get("income_date"),

            description=data.get("description")

        )

    # ------------------------------------------

    def __repr__(self):

        return (

            f"Income("
            f"income_id={self.income_id}, "
            f"user_id={self.user_id}, "
            f"source='{self.source}', "
            f"amount={self.amount}, "
            f"income_date={self.income_date})"

        )