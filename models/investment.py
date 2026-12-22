"""
==========================================================
AI Financial Advisor
Investment Model
==========================================================
"""

from dataclasses import dataclass
from datetime import date


@dataclass
class Investment:
    """
    Investment Model
    """

    investment_id: int = None

    user_id: int = None

    investment_type: str = ""

    investment_name: str = ""

    amount: float = 0.0

    current_value: float = 0.0

    investment_date: date = None

    description: str = ""

    def profit_loss(self):

        return self.current_value - self.amount

    def profit_loss_percentage(self):

        if self.amount == 0:
            return 0

        return round(
            ((self.current_value - self.amount) / self.amount) * 100,
            2
        )

    def to_dict(self):

        return {

            "investment_id": self.investment_id,

            "user_id": self.user_id,

            "investment_type": self.investment_type,

            "investment_name": self.investment_name,

            "amount": self.amount,

            "current_value": self.current_value,

            "investment_date": self.investment_date,

            "description": self.description

        }

    @classmethod
    def from_dict(cls, data):

        return cls(

            investment_id=data.get("investment_id"),

            user_id=data.get("user_id"),

            investment_type=data.get("investment_type"),

            investment_name=data.get("investment_name"),

            amount=data.get("amount"),

            current_value=data.get("current_value"),

            investment_date=data.get("investment_date"),

            description=data.get("description")

        )

    def __repr__(self):

        return (

            f"Investment("
            f"id={self.investment_id}, "
            f"type='{self.investment_type}', "
            f"name='{self.investment_name}', "
            f"amount={self.amount}, "
            f"current_value={self.current_value})"

        )