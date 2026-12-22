"""
==========================================================
AI Financial Advisor
Profile Routes
==========================================================
"""

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)
from datetime import datetime
from services.profile_service import ProfileService


profile_bp = Blueprint(
    "profile",
    __name__,
    url_prefix="/profile"
)


@profile_bp.route("/")
def profile():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user = ProfileService.get_profile(session["user_id"])

    return render_template(
        "profile/profile.html",
        profile=user
    )


@profile_bp.route("/edit", methods=["GET", "POST"])
def edit_profile():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    profile = ProfileService.get_profile(session["user_id"])

    if request.method == "POST":

        profile.full_name = request.form["full_name"]
        profile.phone = request.form["phone"]
        profile.gender = request.form["gender"]
        profile.date_of_birth = datetime.strptime(
            request.form["date_of_birth"],
            "%Y-%m-%d"
        ).date()
        profile.occupation = request.form["occupation"]
        profile.annual_income = float(request.form["annual_income"])
        profile.city = request.form["city"]
        profile.state = request.form["state"]
        profile.country = request.form["country"]

        ProfileService.update_profile(profile)

        flash(
            "Profile updated successfully.",
            "success"
        )

        return redirect(url_for("profile.profile"))

    return render_template(
        "profile/edit_profile.html",
        profile=profile
    )