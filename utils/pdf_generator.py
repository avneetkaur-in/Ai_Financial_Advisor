"""
==========================================================
AI Financial Advisor
PDF Report Generator
==========================================================
"""

import os
from datetime import datetime

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)


class PDFGenerator:

    REPORT_FOLDER = "static/reports/pdf"

    @classmethod
    def generate(
        cls,
        user_id,
        income,
        expense,
        investment,
        prediction
    ):

        if not os.path.exists(cls.REPORT_FOLDER):

            os.makedirs(cls.REPORT_FOLDER)

        filename = (
            f"Financial_Report_{user_id}_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        )

        filepath = os.path.join(

            cls.REPORT_FOLDER,

            filename

        )

        document = SimpleDocTemplate(filepath)

        styles = getSampleStyleSheet()

        story = []

        story.append(
            Paragraph(
                "<b>AI Financial Advisor Report</b>",
                styles["Title"]
            )
        )

        story.append(Spacer(1, 20))

        story.append(
            Paragraph(
                f"<b>Generated:</b> {datetime.now()}",
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 15))

        story.append(
            Paragraph(
                f"<b>Total Income:</b> ₹ {income}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Total Expense:</b> ₹ {expense}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Total Investment:</b> ₹ {investment}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Total Savings:</b> ₹ {income-expense}",
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 15))

        story.append(
            Paragraph(
                f"<b>Financial Health Score:</b> "
                f"{prediction.financial_health_score}",
                styles["Heading2"]
            )
        )

        story.append(Spacer(1, 15))

        story.append(
            Paragraph(
                "<b>Machine Learning Prediction</b>",
                styles["Heading2"]
            )
        )

        story.append(
            Paragraph(
                prediction.prediction,
                styles["BodyText"]
            )
        )

        story.append(Spacer(1, 15))

        story.append(
            Paragraph(
                "<b>Recommendation</b>",
                styles["Heading2"]
            )
        )

        story.append(
            Paragraph(
                prediction.recommendation,
                styles["BodyText"]
            )
        )

        document.build(story)

        return filename, filepath