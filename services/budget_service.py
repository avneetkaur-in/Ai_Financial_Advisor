"""
==========================================================
AI Financial Advisor
Budget Service
==========================================================
"""

from models.budget import Budget
from database.connection import OracleConnection


class BudgetService:

    # --------------------------------------------------
    # Add Budget
    # --------------------------------------------------

    @staticmethod
    def add_budget(budget: Budget):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            INSERT INTO budget
            (
                user_id,
                category,
                monthly_limit,
                month,
                year
            )
            VALUES
            (
                :user_id,
                :category,
                :monthly_limit,
                :month,
                :year
            )
            """,
            {
                "user_id": budget.user_id,
                "category": budget.category,
                "monthly_limit": budget.monthly_limit,
                "month": budget.month,
                "year": budget.year
            }
        )

        OracleConnection.commit()

        return True

    # --------------------------------------------------
    # Get All Budgets
    # --------------------------------------------------

    @staticmethod
    def get_all_budgets(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                budget_id,
                user_id,
                category,
                monthly_limit,
                month,
                year
            FROM budget
            WHERE user_id=:user_id
            ORDER BY year DESC, month
            """,
            {
                "user_id": user_id
            }
        )

        rows = cursor.fetchall()

        budgets = []

        for row in rows:

            budgets.append(

                Budget(

                    budget_id=row[0],

                    user_id=row[1],

                    category=row[2],

                    monthly_limit=row[3],

                    month=row[4],

                    year=row[5]

                )

            )

        return budgets

    # --------------------------------------------------
    # Get Budget By ID
    # --------------------------------------------------

    @staticmethod
    def get_budget_by_id(budget_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                budget_id,
                user_id,
                category,
                monthly_limit,
                month,
                year
            FROM budget
            WHERE budget_id=:budget_id
            """,
            {
                "budget_id": budget_id
            }
        )

        row = cursor.fetchone()

        if row is None:

            return None

        return Budget(

            budget_id=row[0],

            user_id=row[1],

            category=row[2],

            monthly_limit=row[3],

            month=row[4],

            year=row[5]

        )

    # --------------------------------------------------
    # Update Budget
    # --------------------------------------------------

    @staticmethod
    def update_budget(budget: Budget):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            UPDATE budget
            SET
                category=:category,
                monthly_limit=:monthly_limit,
                month=:month,
                year=:year
            WHERE budget_id=:budget_id
            """,
            {
                "category": budget.category,
                "monthly_limit": budget.monthly_limit,
                "month": budget.month,
                "year": budget.year,
                "budget_id": budget.budget_id
            }
        )

        OracleConnection.commit()

        return True

    # --------------------------------------------------
    # Delete Budget
    # --------------------------------------------------

    @staticmethod
    def delete_budget(budget_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            DELETE FROM budget
            WHERE budget_id=:budget_id
            """,
            {
                "budget_id": budget_id
            }
        )

        OracleConnection.commit()

        return True

    # --------------------------------------------------
    # Total Budget
    # --------------------------------------------------

    @staticmethod
    def get_total_budget(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT NVL(SUM(monthly_limit),0)
            FROM budget
            WHERE user_id=:user_id
            """,
            {
                "user_id": user_id
            }
        )

        return cursor.fetchone()[0]

    # --------------------------------------------------
    # Budget vs Expense
    # --------------------------------------------------

    @staticmethod
    def get_budget_vs_expense(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                b.category,
                b.monthly_limit,
                NVL(SUM(e.amount),0) AS spent
            FROM budget b
            LEFT JOIN expense e
            ON b.user_id=e.user_id
            AND b.category=e.category

            WHERE b.user_id=:user_id

            GROUP BY
            b.category,
            b.monthly_limit
            """,
            {
                "user_id": user_id
            }
        )

        return cursor.fetchall()

    # --------------------------------------------------
    # Budget Utilization
    # --------------------------------------------------

    @staticmethod
    def get_budget_utilization(user_id):

        data = BudgetService.get_budget_vs_expense(user_id)

        result = []

        for category, budget, spent in data:

            percent = 0

            if budget > 0:

                percent = round((spent / budget) * 100, 2)

            result.append({

                "category": category,

                "budget": budget,

                "spent": spent,

                "remaining": budget - spent,

                "percentage": percent,

                "status": (
                    "Exceeded"
                    if percent > 100
                    else "Within Budget"
                )

            })

        return result