# Loads all application settings from .env
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Flask
    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "Replace_This_Secret_Key_Before_Production"
    )

    DEBUG = os.getenv("FLASK_DEBUG", "False").lower() == "true"

    # Application settings
    APP_NAME = os.getenv("APP_NAME", "AI Financial Advisor")
    APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

    # Oracle Database settings
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", 1521))
    DB_SERVICE = os.getenv("DB_SERVICE", "ORCLPBD")

    # Easy-to-use Oracle DSN
    ORACLE_DSN = (
        f"{DB_HOST}:{DB_PORT}/{DB_SERVICE}"
    )

    # Machine Learning settings
    # this tell the application where the trained model and scaler files are located or stored
    MODEL_PATH = os.getenv(
        "MODEL_PATH",
        "ml/model.pkl"
    )

    SCALER_PATH = os.getenv(
        "SCALER_PATH",
        "ml/scaler.pkl"
    )

    # Reports settings
    REPORT_FOLDER = os.getenv(
        "REPORT_FOLDER",
        "static/reports/pdf"
    )

    # Uploads settings
    UPLOAD_FOLDER = os.getenv(
        "UPLOAD_FOLDER",
        "uploads"
    )

    # Session settings
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    # Change to True when deploying with HTTPS
    SESSION_COOKIE_SECURE = False

    PERMANENT_SESSION_LIFETIME = 3600

    # Misc
    # Maximum allowed size for uploaded files
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False
    SESSION_COOKIE_SECURE = True

# create a dictionary 
# switch between different configurations based on the environment it is running in.
config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig
}