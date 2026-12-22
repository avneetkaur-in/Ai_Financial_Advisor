"""
==========================================================
AI Financial Advisor
Expense Routes
==========================================================
"""

from datetime import datetime

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from models.expense import Expense
from services.expense_service import ExpenseService


expense_bp = Blueprint(
    "expense",
    __name__,
    url_prefix="/expense"
)


# --------------------------------------------------
# Expense List
# --------------------------------------------------

@expense_bp.route("/")
def expense():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    expense_list = ExpenseService.get_all_expenses(user_id)

    total_expenses = ExpenseService.get_total_expenses(user_id)

    return render_template(
        "expense/expense.html",
        expense_list=expense_list,
        total_expenses=total_expenses
    )


# --------------------------------------------------
# Add Expense
# --------------------------------------------------

@expense_bp.route("/add", methods=["GET", "POST"])
def add_expense():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":

        expense = Expense(

            user_id=session["user_id"],

            category=request.form["category"],

            amount=float(request.form["amount"]),

            expense_date=datetime.strptime(
                request.form["expense_date"],
                "%Y-%m-%d"
            ).date(),

            description=request.form["description"]

        )

        ExpenseService.add_expense(expense)

        flash(
            "Expense added successfully.",
            "success"
        )

        return redirect(
            url_for("expense.expense")
        )

    return render_template(
        "expense/add_expense.html"
    )


# --------------------------------------------------
# Edit Expense
# --------------------------------------------------

@expense_bp.route("/edit/<int:expense_id>", methods=["GET", "POST"])
def edit_expense(expense_id):

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    expense = ExpenseService.get_expense_by_id(expense_id)

    if expense is None:

        flash(
            "Expense record not found.",
            "danger"
        )

        return redirect(
            url_for("expense.expense")
        )

    if request.method == "POST":

        expense.category = request.form["category"]

        expense.amount = float(
            request.form["amount"]
        )

        expense.expense_date = datetime.strptime(
            request.form["expense_date"],
            "%Y-%m-%d"
        ).date()

        expense.description = request.form[
            "description"
        ]

        ExpenseService.update_expense(expense)

        flash(
            "Expense updated successfully.",
            "success"
        )

        return redirect(
            url_for("expense.expense")
        )

    return render_template(
        "expense/edit_expense.html",
        expense=expense
    )


# --------------------------------------------------
# Delete Expense
# --------------------------------------------------

@expense_bp.route("/delete/<int:expense_id>")
def delete_expense(expense_id):

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    ExpenseService.delete_expense(expense_id)

    flash(
        "Expense deleted successfully.",
        "success"
    )

    return redirect(
        url_for("expense.expense")
    )