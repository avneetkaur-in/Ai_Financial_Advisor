"""
==========================================================
AI Financial Advisor
Investment Routes
==========================================================
"""

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)
from datetime import datetime
from models.investment import Investment
from services.investment_service import InvestmentService


investment_bp = Blueprint(
    "investment",
    __name__,
    url_prefix="/investment"
)


# --------------------------------------------------
# Investment List
# --------------------------------------------------

@investment_bp.route("/")
def investment():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    investment_list = InvestmentService.get_all_investments(user_id)

    summary = InvestmentService.get_dashboard_summary(user_id)

    return render_template(
        "investment/investment.html",
        investment_list=investment_list,
        summary=summary
    )


# --------------------------------------------------
# Add Investment
# --------------------------------------------------

@investment_bp.route("/add", methods=["GET", "POST"])
def add_investment():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":

        investment = Investment(

            user_id=session["user_id"],

            investment_type=request.form["investment_type"],

            investment_name=request.form["investment_name"],

            amount=float(request.form["amount"]),

            current_value=float(request.form["current_value"]),

            investment_date=datetime.strptime(
                request.form["investment_date"],
                "%Y-%m-%d"
            ).date(),

            description=request.form["description"]

        )

        InvestmentService.add_investment(investment)

        flash(
            "Investment added successfully.",
            "success"
        )

        return redirect(
            url_for("investment.investment")
        )

    return render_template(
        "investment/add_investment.html"
    )


# --------------------------------------------------
# Edit Investment
# --------------------------------------------------

@investment_bp.route("/edit/<int:investment_id>", methods=["GET", "POST"])
def edit_investment(investment_id):

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    investment = InvestmentService.get_investment_by_id(investment_id)

    if investment is None:

        flash(
            "Investment not found.",
            "danger"
        )

        return redirect(
            url_for("investment.investment")
        )

    if request.method == "POST":

        investment.investment_type = request.form["investment_type"]

        investment.investment_name = request.form["investment_name"]

        investment.amount = float(request.form["amount"])

        investment.current_value = float(request.form["current_value"])

        investment.investment_date = datetime.strptime(
            request.form["investment_date"],
            "%Y-%m-%d"
        ).date()

        investment.description = request.form["description"]

        InvestmentService.update_investment(investment)

        flash(
            "Investment updated successfully.",
            "success"
        )

        return redirect(
            url_for("investment.investment")
        )

    return render_template(
        "investment/edit_investment.html",
        investment=investment
    )


# --------------------------------------------------
# Delete Investment
# --------------------------------------------------

@investment_bp.route("/delete/<int:investment_id>")
def delete_investment(investment_id):

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    InvestmentService.delete_investment(investment_id)

    flash(
        "Investment deleted successfully.",
        "success"
    )

    return redirect(
        url_for("investment.investment")
    )