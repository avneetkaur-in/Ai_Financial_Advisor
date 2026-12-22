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
from models.income import Income
from services.income_service import IncomeService


income_bp = Blueprint(
    "income",
    __name__,
    url_prefix="/income"
)


# --------------------------------------------------
# Income List
# --------------------------------------------------

@income_bp.route("/")
def income():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    income_list = IncomeService.get_all_income(user_id)

    total_income = IncomeService.get_total_income(user_id)

    return render_template(
        "income/income.html",
        income_list=income_list,
        total_income=total_income
    )


# --------------------------------------------------
# Add Income
# --------------------------------------------------

@income_bp.route("/add", methods=["GET", "POST"])
def add_income():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":

        income = Income(

            user_id=session["user_id"],

            source=request.form["source"],

            amount=float(request.form["amount"]),

            income_date=datetime.strptime(
                request.form["income_date"],
                "%Y-%m-%d"
            ).date(),

            description=request.form["description"]

        )

        IncomeService.add_income(income)

        flash(
            "Income added successfully.",
            "success"
        )

        return redirect(
            url_for("income.income")
        )

    return render_template(
        "income/add_income.html"
    )


# --------------------------------------------------
# Edit Income
# --------------------------------------------------

@income_bp.route("/edit/<int:income_id>", methods=["GET", "POST"])
def edit_income(income_id):

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    income = IncomeService.get_income_by_id(income_id)

    if income is None:

        flash(
            "Income record not found.",
            "danger"
        )

        return redirect(
            url_for("income.income")
        )

    if request.method == "POST":

        income.source = request.form["source"]

        income.amount = float(
            request.form["amount"]
        )

        income.income_date = datetime.strptime(
            request.form["income_date"],
            "%Y-%m-%d"
        ).date()

        income.description = request.form[
            "description"
        ]

        IncomeService.update_income(income)

        flash(
            "Income updated successfully.",
            "success"
        )

        return redirect(
            url_for("income.income")
        )

    return render_template(
        "income/edit_income.html",
        income=income
    )


# --------------------------------------------------
# Delete Income
# --------------------------------------------------

@income_bp.route("/delete/<int:income_id>")
def delete_income(income_id):

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    IncomeService.delete_income(income_id)

    flash(
        "Income deleted successfully.",
        "success"
    )

    return redirect(
        url_for("income.income")
    )