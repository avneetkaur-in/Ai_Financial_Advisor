"""
==========================================================
AI Financial Advisor
Prediction Service
==========================================================
"""

import os
import joblib
import numpy as np

from models.prediction import Prediction


class PredictionService:

    MODEL_PATH = "ml/model.pkl"
    SCALER_PATH = "ml/scaler.pkl"

    model = None
    scaler = None

    # --------------------------------------------------
    # Load ML Model
    # --------------------------------------------------

    @classmethod
    def load_model(cls):

        if cls.model is None and os.path.exists(cls.MODEL_PATH):

            cls.model = joblib.load(cls.MODEL_PATH)

        if cls.scaler is None and os.path.exists(cls.SCALER_PATH):

            cls.scaler = joblib.load(cls.SCALER_PATH)

    # --------------------------------------------------
    # Financial Health Score
    # --------------------------------------------------

    @staticmethod
    def calculate_health_score(
        income,
        expense,
        investment
    ):

        if income <= 0:

            return 0

        savings = income - expense

        score = 50

        savings_ratio = savings / income

        investment_ratio = investment / income

        score += savings_ratio * 30

        score += investment_ratio * 20

        score = max(0, min(100, score))

        return round(score, 2)

    # --------------------------------------------------
    # Recommendation
    # --------------------------------------------------

    @staticmethod
    def get_recommendation(score):

        if score >= 85:

            return (
                "Excellent financial health. "
                "Continue investing consistently."
            )

        elif score >= 70:

            return (
                "Good financial health. "
                "Try increasing monthly savings."
            )

        elif score >= 50:

            return (
                "Average financial health. "
                "Reduce unnecessary expenses."
            )

        else:

            return (
                "High financial risk. "
                "Focus on budgeting and savings."
            )

    # --------------------------------------------------
    # Predict
    # --------------------------------------------------

    @classmethod
    def predict(
        cls,
        user_id,
        income,
        expense,
        investment
    ):

        cls.load_model()

        savings = income - expense

        health_score = cls.calculate_health_score(

            income,

            expense,

            investment

        )

        prediction_text = "Prediction Unavailable"

        if cls.model is not None:

            try:

                features = np.array([[
                    income,
                    expense,
                    investment,
                    savings
                ]])

                if cls.scaler is not None:

                    features = cls.scaler.transform(features)

                result = cls.model.predict(features)

                prediction_text = str(result[0])

            except Exception:

                prediction_text = "Prediction Failed"

        recommendation = cls.get_recommendation(
            health_score
        )

        return Prediction(

            user_id=user_id,

            income=income,

            expense=expense,

            investment=investment,

            savings=savings,

            financial_health_score=health_score,

            prediction=prediction_text,

            recommendation=recommendation

        )