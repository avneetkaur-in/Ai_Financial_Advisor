import os
from flask import Flask, render_template
from config import config
def create_app():
    # create the actual Flask application 
    app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
    )
    # Load Configuration
    app.config.from_object(config["default"])
    # Create Required Directories
    os.makedirs("logs", exist_ok=True)
    os.makedirs("uploads", exist_ok=True)
    os.makedirs("static/reports/pdf", exist_ok=True)
    os.makedirs("static/reports/charts", exist_ok=True)
    # Register Blueprints
    # These imports are placed here to avoid circular imports.
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.income import income_bp
    from routes.expense import expense_bp
    from routes.investment import investment_bp
    from routes.budget import budget_bp
    from routes.prediction import prediction_bp
    from routes.report import report_bp
    from routes.profile import profile_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(income_bp)
    app.register_blueprint(expense_bp)
    app.register_blueprint(investment_bp)
    app.register_blueprint(budget_bp)
    app.register_blueprint(prediction_bp)
    app.register_blueprint(report_bp)
    app.register_blueprint(profile_bp)
   
    # Temporary Home Route
    @app.route("/")
    def home():
        return render_template("landing.html")

    # Error Handlers
    @app.errorhandler(404)
    def page_not_found(error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def internal_server_error(error):
        return render_template("errors/500.html"), 500

    return app
# application instance
app = create_app()

if __name__ == "__main__":
    app.run(debug=True)