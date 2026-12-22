from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from models.user import User
from services.auth_service import AuthService
# auth_bp is the Blueprint for authentication routes
auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)
# --------------------------------------------------
# Register
# --------------------------------------------------

@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not full_name:
            flash("Full Name is required.", "danger")
            return render_template("auth/register.html")

        if not email:
            flash("Email is required.", "danger")
            return render_template("auth/register.html")

        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return render_template("auth/register.html")

        user = User(
            full_name=full_name,
            email=email,
            phone=phone,
            password_hash=password
        )

        success, message = AuthService.register_user(user)

        if success:

            flash(message, "success")

            return redirect(
                url_for("auth.login")
            )

        flash(message, "danger")

    return render_template("auth/register.html")


# --------------------------------------------------
# Login
# --------------------------------------------------

@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()

        password = request.form.get("password", "")

        success, result = AuthService.login_user(
            email,
            password
        )

        if success:

            session["user_id"] = result.user_id
            session["user_name"] = result.full_name

            flash(
                f"Welcome {result.full_name}",
                "success"
            )

            return redirect(
                url_for("dashboard.dashboard")
            )

        flash(result, "danger")

    return render_template(
        "auth/login.html"
    )


# --------------------------------------------------
# Logout
# --------------------------------------------------

@auth_bp.route("/logout")
def logout():

    session.clear()

    flash(
        "Logged out successfully.",
        "success"
    )

    return redirect(
        url_for("auth.login")
    )