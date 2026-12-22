"""
==========================================================
AI Financial Advisor
Chart Generator
==========================================================
"""

import os
import matplotlib.pyplot as plt


class ChartGenerator:

    CHART_FOLDER = "static/charts"

    @classmethod
    def generate_financial_chart(
        cls,
        user_id,
        income,
        expense,
        investment
    ):

        if not os.path.exists(cls.CHART_FOLDER):
            os.makedirs(cls.CHART_FOLDER)

        filename = f"financial_chart_{user_id}.png"

        filepath = os.path.join(
            cls.CHART_FOLDER,
            filename
        )

        labels = [
            "Income",
            "Expense",
            "Investment"
        ]

        values = [
            income,
            expense,
            investment
        ]

        plt.figure(figsize=(7, 5))

        plt.bar(labels, values)

        plt.title("Financial Overview")

        plt.ylabel("Amount (₹)")

        plt.tight_layout()

        plt.savefig(filepath)

        plt.close()

        return filename