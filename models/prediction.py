"""
==========================================================
AI Financial Advisor
Prediction Model
==========================================================
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Prediction:
    """
    Stores AI prediction results.
    """

    prediction_id: int = None

    user_id: int = None

    income: float = 0.0

    expense: float = 0.0

    investment: float = 0.0

    savings: float = 0.0

    financial_health_score: float = 0.0

    prediction: str = ""

    recommendation: str = ""

    created_at: datetime = None

    def to_dict(self):

        return {

            "prediction_id": self.prediction_id,

            "user_id": self.user_id,

            "income": self.income,

            "expense": self.expense,

            "investment": self.investment,

            "savings": self.savings,

            "financial_health_score": self.financial_health_score,

            "prediction": self.prediction,

            "recommendation": self.recommendation,

            "created_at": self.created_at

        }

    @classmethod
    def from_dict(cls, data):

        return cls(

            prediction_id=data.get("prediction_id"),

            user_id=data.get("user_id"),

            income=data.get("income"),

            expense=data.get("expense"),

            investment=data.get("investment"),

            savings=data.get("savings"),

            financial_health_score=data.get("financial_health_score"),

            prediction=data.get("prediction"),

            recommendation=data.get("recommendation"),

            created_at=data.get("created_at")

        )

    def __repr__(self):

        return (

            f"Prediction("
            f"user_id={self.user_id}, "
            f"health_score={self.financial_health_score}, "
            f"prediction='{self.prediction}')"

        )