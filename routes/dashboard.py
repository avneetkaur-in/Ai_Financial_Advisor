"""
==========================================================
AI Financial Advisor
Dashboard Routes
==========================================================
"""

from flask import (
    Blueprint,
    render_template,
    session,
    redirect,
    url_for
)

from services.dashboard_service import DashboardService

dashboard_bp = Blueprint(
    "dashboard",
    __name__,
    url_prefix="/dashboard"
)


# --------------------------------------------------
# Dashboard
# --------------------------------------------------

@dashboard_bp.route("/")
def dashboard():

    # User must be logged in
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    summary = DashboardService.get_dashboard_summary(user_id)

    transactions = DashboardService.get_recent_transactions(user_id)

    return render_template(
        "dashboard/dashboard.html",
        summary=summary,
        transactions=transactions
    )