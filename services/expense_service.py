"""
==========================================================
AI Financial Advisor
Expense Service
==========================================================
"""

from models.expense import Expense
from database.connection import OracleConnection


class ExpenseService:

    # --------------------------------------------------
    # Add Expense
    # --------------------------------------------------

    @staticmethod
    def add_expense(expense: Expense):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            INSERT INTO expense
            (
                user_id,
                category,
                amount,
                expense_date,
                description
            )
            VALUES
            (
                :user_id,
                :category,
                :amount,
                :expense_date,
                :description
            )
            """,
            {
                "user_id": expense.user_id,
                "category": expense.category,
                "amount": expense.amount,
                "expense_date": expense.expense_date,
                "description": expense.description
            }
        )

        OracleConnection.commit()

        return True

    # --------------------------------------------------
    # Get All Expenses
    # --------------------------------------------------

    @staticmethod
    def get_all_expenses(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                expense_id,
                user_id,
                category,
                amount,
                expense_date,
                description
            FROM expense
            WHERE user_id=:user_id
            ORDER BY expense_date DESC
            """,
            {
                "user_id": user_id
            }
        )

        rows = cursor.fetchall()

        expenses = []

        for row in rows:

            expenses.append(

                Expense(

                    expense_id=row[0],

                    user_id=row[1],

                    category=row[2],

                    amount=row[3],

                    expense_date=row[4],

                    description=row[5]

                )

            )

        return expenses

    # --------------------------------------------------
    # Get Expense By ID
    # --------------------------------------------------

    @staticmethod
    def get_expense_by_id(expense_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                expense_id,
                user_id,
                category,
                amount,
                expense_date,
                description
            FROM expense
            WHERE expense_id=:expense_id
            """,
            {
                "expense_id": expense_id
            }
        )

        row = cursor.fetchone()

        if row is None:

            return None

        return Expense(

            expense_id=row[0],

            user_id=row[1],

            category=row[2],

            amount=row[3],

            expense_date=row[4],

            description=row[5]

        )

    # --------------------------------------------------
    # Update Expense
    # --------------------------------------------------

    @staticmethod
    def update_expense(expense: Expense):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            UPDATE expense
            SET
                category=:category,
                amount=:amount,
                expense_date=:expense_date,
                description=:description
            WHERE expense_id=:expense_id
            """,
            {
                "category": expense.category,
                "amount": expense.amount,
                "expense_date": expense.expense_date,
                "description": expense.description,
                "expense_id": expense.expense_id
            }
        )

        OracleConnection.commit()

        return True

    # --------------------------------------------------
    # Delete Expense
    # --------------------------------------------------

    @staticmethod
    def delete_expense(expense_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            DELETE FROM expense
            WHERE expense_id=:expense_id
            """,
            {
                "expense_id": expense_id
            }
        )

        OracleConnection.commit()

        return True

    # --------------------------------------------------
    # Total Expenses
    # --------------------------------------------------

    @staticmethod
    def get_total_expenses(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT NVL(SUM(amount),0)
            FROM expense
            WHERE user_id=:user_id
            """,
            {
                "user_id": user_id
            }
        )

        return cursor.fetchone()[0]

    # --------------------------------------------------
    # Monthly Expense Summary
    # --------------------------------------------------

    @staticmethod
    def get_monthly_expenses(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                TO_CHAR(expense_date,'Mon'),
                SUM(amount)
            FROM expense
            WHERE user_id=:user_id
            GROUP BY
                TO_CHAR(expense_date,'Mon'),
                EXTRACT(MONTH FROM expense_date)
            ORDER BY
                EXTRACT(MONTH FROM expense_date)
            """,
            {
                "user_id": user_id
            }
        )

        return cursor.fetchall()

    # --------------------------------------------------
    # Expense Category Summary
    # --------------------------------------------------

    @staticmethod
    def get_category_summary(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                category,
                SUM(amount)
            FROM expense
            WHERE user_id=:user_id
            GROUP BY category
            ORDER BY SUM(amount) DESC
            """,
            {
                "user_id": user_id
            }
        )

        return cursor.fetchall()