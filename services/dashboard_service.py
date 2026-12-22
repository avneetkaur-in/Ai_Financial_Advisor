"""
==========================================================
AI Financial Advisor
Dashboard Service
==========================================================
"""

from database.connection import OracleConnection


class DashboardService:

    # --------------------------------------------------
    # Dashboard Summary
    # --------------------------------------------------

    @staticmethod
    def get_dashboard_summary(user_id):

        cursor = OracleConnection.get_cursor()

        summary = {
            "total_income": 0,
            "total_expense": 0,
            "remaining_budget": 0,
            "total_investment": 0,
            "financial_health": 0
        }

        try:

            # ---------------- Income ----------------

            cursor.execute(
                """
                SELECT NVL(SUM(amount),0)
                FROM income
                WHERE user_id=:user_id
                """,
                {"user_id": user_id}
            )

            summary["total_income"] = cursor.fetchone()[0]

            # ---------------- Expense ----------------

            cursor.execute(
                """
                SELECT NVL(SUM(amount),0)
                FROM expense
                WHERE user_id=:user_id
                """,
                {"user_id": user_id}
            )

            summary["total_expense"] = cursor.fetchone()[0]

            # ---------------- Investment ----------------

            cursor.execute(
                """
                SELECT NVL(SUM(amount),0)
                FROM investment
                WHERE user_id=:user_id
                """,
                {"user_id": user_id}
            )

            summary["total_investment"] = cursor.fetchone()[0]

            # ---------------- Remaining Budget ----------------

            summary["remaining_budget"] = (
                summary["total_income"]
                - summary["total_expense"]
            )

            # ---------------- Financial Health ----------------

            income = summary["total_income"]
            expense = summary["total_expense"]

            if income == 0:

                score = 0

            else:

                ratio = expense / income

                score = max(0, round((1 - ratio) * 100))

            summary["financial_health"] = score

            return summary

        except Exception as e:

            print(e)

            return summary

    # --------------------------------------------------
    # Recent Transactions
    # --------------------------------------------------

    @staticmethod
    def get_recent_transactions(user_id):

        cursor = OracleConnection.get_cursor()

        transactions = []

        try:

            cursor.execute(
                """
                SELECT
                    source,
                    amount,
                    income_date,
                    'Income'
                FROM income
                WHERE user_id=:user_id

                UNION ALL

                SELECT
                    category,
                    amount,
                    expense_date,
                    'Expense'
                FROM expense
                WHERE user_id=:user_id

                ORDER BY 3 DESC
                FETCH FIRST 10 ROWS ONLY
                """,
                {
                    "user_id": user_id
                }
            )

            rows = cursor.fetchall()

            for row in rows:

                transactions.append({

                    "title": row[0],

                    "amount": row[1],

                    "date": row[2],

                    "type": row[3]

                })

            return transactions

        except Exception:

            return []