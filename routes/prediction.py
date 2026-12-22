"""
==========================================================
AI Financial Advisor
Prediction Routes
==========================================================
"""

from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    session
)

from services.income_service import IncomeService
from services.expense_service import ExpenseService
from services.investment_service import InvestmentService
from services.prediction_service import PredictionService


prediction_bp = Blueprint(
    "prediction",
    __name__,
    url_prefix="/prediction"
)


# --------------------------------------------------
# AI Prediction Dashboard
# --------------------------------------------------

@prediction_bp.route("/")
def prediction():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    total_income = IncomeService.get_total_income(user_id)

    total_expense = ExpenseService.get_total_expenses(user_id)

    total_investment = InvestmentService.get_total_invested(user_id)

    result = PredictionService.predict(

        user_id=user_id,

        income=total_income,

        expense=total_expense,

        investment=total_investment

    )

    return render_template(

        "prediction/prediction.html",

        prediction=result

    )