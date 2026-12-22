"""
==========================================================
AI Financial Advisor
Report Service
==========================================================
"""

import os
from datetime import datetime

from models.report import Report
from utils.pdf_generator import PDFGenerator


class ReportService:

    REPORT_FOLDER = "static/reports/pdf"

    # --------------------------------------------------
    # Create Text Report
    # --------------------------------------------------

    @classmethod
    def create_report(
        cls,
        user_id,
        report_type,
        file_content
    ):

        if not os.path.exists(cls.REPORT_FOLDER):
            os.makedirs(cls.REPORT_FOLDER)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        filename = f"{report_type}_{user_id}_{timestamp}.txt"

        filepath = os.path.join(
            cls.REPORT_FOLDER,
            filename
        )

        with open(
            filepath,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(file_content)

        return Report(

            user_id=user_id,

            report_type=report_type,

            file_name=filename,

            file_path=filepath,

            generated_at=datetime.now(),

            status="Generated"

        )

    # --------------------------------------------------
    # Create PDF Report
    # --------------------------------------------------

    @staticmethod
    def create_pdf_report(
        user_id,
        income,
        expense,
        investment,
        prediction
    ):

        filename, filepath = PDFGenerator.generate(

            user_id,

            income,

            expense,

            investment,

            prediction

        )

        return Report(

            user_id=user_id,

            report_type="PDF Report",

            file_name=filename,

            file_path=filepath,

            generated_at=datetime.now(),

            status="Generated"

        )

    # --------------------------------------------------
    # Generate Summary
    # --------------------------------------------------

    @staticmethod
    def generate_summary(
        income,
        expense,
        investment,
        prediction
    ):

        savings = income - expense

        report = f"""
===========================================
AI FINANCIAL ADVISOR REPORT
===========================================

Total Income      : ₹ {income}

Total Expense     : ₹ {expense}

Total Investment  : ₹ {investment}

Savings           : ₹ {savings}

Financial Score   : {prediction.financial_health_score}

Prediction

{prediction.prediction}

Recommendation

{prediction.recommendation}

===========================================

Generated Successfully

===========================================
"""

        return report

    # --------------------------------------------------
    # Report Exists
    # --------------------------------------------------

    @staticmethod
    def report_exists(path):

        return os.path.exists(path)

    # --------------------------------------------------
    # Delete Report
    # --------------------------------------------------

    @staticmethod
    def delete_report(path):

        if os.path.exists(path):

            os.remove(path)

            return True

        return False