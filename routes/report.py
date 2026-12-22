"""
==========================================================
AI Financial Advisor
Report Routes
==========================================================
"""
import os
from utils.chart_generator import ChartGenerator
from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    session,
    flash,
    send_from_directory
)

from services.income_service import IncomeService
from services.expense_service import ExpenseService
from services.investment_service import InvestmentService
from services.prediction_service import PredictionService
from services.report_service import ReportService


report_bp = Blueprint(
    "report",
    __name__,
    url_prefix="/report"
)


# --------------------------------------------------
# Report Dashboard
# --------------------------------------------------

@report_bp.route("/")
def report():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    income = IncomeService.get_total_income(user_id)

    expense = ExpenseService.get_total_expenses(user_id)

    investment = InvestmentService.get_total_invested(user_id)

    prediction = PredictionService.predict(

        user_id=user_id,

        income=income,

        expense=expense,

        investment=investment

    )


    report = ReportService.create_pdf_report(

    user_id,

    income,

    expense,

    investment,

    prediction

)

    flash(

        "Financial report generated successfully.",

        "success"

    )
    chart = ChartGenerator.generate_financial_chart(

    user_id,

    income,

    expense,

    investment

    )
    return render_template(

    "report/report.html",

    report=report,

    prediction=prediction,

    income=income,

    expense=expense,

    investment=investment,

    chart=chart

    )
# --------------------------------------------------
# View Generated PDF
# --------------------------------------------------

@report_bp.route("/view/<path:filename>")
def view_pdf(filename):

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    # Security check:
    # Make sure the PDF belongs to the logged-in user
    if f"_{user_id}_" not in filename:
        flash(
            "You are not authorized to view this report.",
            "danger"
        )

        return redirect(url_for("report.report"))

    report_folder = os.path.abspath(
        ReportService.REPORT_FOLDER
    )

    return send_from_directory(
        report_folder,
        filename
    )
