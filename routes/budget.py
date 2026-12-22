"""
==========================================================
AI Financial Advisor
Budget Routes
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

from models.budget import Budget
from services.budget_service import BudgetService


budget_bp = Blueprint(
    "budget",
    __name__,
    url_prefix="/budget"
)


# --------------------------------------------------
# Budget List
# --------------------------------------------------

@budget_bp.route("/")
def budget():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    budget_list = BudgetService.get_all_budgets(user_id)

    total_budget = BudgetService.get_total_budget(user_id)

    utilization = BudgetService.get_budget_utilization(user_id)

    return render_template(
        "budget/budget.html",
        budget_list=budget_list,
        total_budget=total_budget,
        utilization=utilization
    )


# --------------------------------------------------
# Add Budget
# --------------------------------------------------

@budget_bp.route("/add", methods=["GET", "POST"])
def add_budget():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":

        budget = Budget(

            user_id=session["user_id"],

            category=request.form["category"],

            monthly_limit=float(request.form["monthly_limit"]),

            month=request.form["month"],

            year=int(request.form["year"])

        )

        BudgetService.add_budget(budget)

        flash(
            "Budget added successfully.",
            "success"
        )

        return redirect(
            url_for("budget.budget")
        )

    return render_template(
        "budget/add_budget.html"
    )


# --------------------------------------------------
# Edit Budget
# --------------------------------------------------

@budget_bp.route("/edit/<int:budget_id>", methods=["GET", "POST"])
def edit_budget(budget_id):

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    budget = BudgetService.get_budget_by_id(budget_id)

    if budget is None:

        flash(
            "Budget not found.",
            "danger"
        )

        return redirect(
            url_for("budget.budget")
        )

    if request.method == "POST":

        budget.category = request.form["category"]

        budget.monthly_limit = float(
            request.form["monthly_limit"]
        )

        budget.month = request.form["month"]

        budget.year = int(
            request.form["year"]
        )

        BudgetService.update_budget(budget)

        flash(
            "Budget updated successfully.",
            "success"
        )

        return redirect(
            url_for("budget.budget")
        )

    return render_template(
        "budget/edit_budget.html",
        budget=budget
    )


# --------------------------------------------------
# Delete Budget
# --------------------------------------------------

@budget_bp.route("/delete/<int:budget_id>")
def delete_budget(budget_id):

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    BudgetService.delete_budget(budget_id)

    flash(
        "Budget deleted successfully.",
        "success"
    )

    return redirect(
        url_for("budget.budget")
    )