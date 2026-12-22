"""
==========================================================
AI Financial Advisor
Expense Model
==========================================================
"""

from dataclasses import dataclass
from datetime import date


@dataclass
class Expense:
    """
    Expense Model
    """

    expense_id: int = None

    user_id: int = None

    category: str = ""

    amount: float = 0.0

    expense_date: date = None

    description: str = ""

    def to_dict(self):

        return {

            "expense_id": self.expense_id,

            "user_id": self.user_id,

            "category": self.category,

            "amount": self.amount,

            "expense_date": self.expense_date,

            "description": self.description

        }

    @classmethod
    def from_dict(cls, data):

        return cls(

            expense_id=data.get("expense_id"),

            user_id=data.get("user_id"),

            category=data.get("category"),

            amount=data.get("amount"),

            expense_date=data.get("expense_date"),

            description=data.get("description")

        )

    def __repr__(self):

        return (

            f"Expense("
            f"expense_id={self.expense_id}, "
            f"user_id={self.user_id}, "
            f"category='{self.category}', "
            f"amount={self.amount}, "
            f"expense_date={self.expense_date})"

        )