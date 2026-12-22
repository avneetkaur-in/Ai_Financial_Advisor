"""
==========================================================
AI Financial Advisor
Income Service
==========================================================
"""

from models.income import Income
from database.connection import OracleConnection


class IncomeService:

    # --------------------------------------------------
    # Add Income
    # --------------------------------------------------

    @staticmethod
    def add_income(income: Income):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            INSERT INTO income
            (
                user_id,
                source,
                amount,
                income_date,
                description
            )
            VALUES
            (
                :user_id,
                :source,
                :amount,
                :income_date,
                :description
            )
            """,
            {
                "user_id": income.user_id,
                "source": income.source,
                "amount": income.amount,
                "income_date": income.income_date,
                "description": income.description
            }
        )

        OracleConnection.commit()

        return True

    # --------------------------------------------------
    # Get All Income
    # --------------------------------------------------

    @staticmethod
    def get_all_income(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                income_id,
                user_id,
                source,
                amount,
                income_date,
                description
            FROM income
            WHERE user_id=:user_id
            ORDER BY income_date DESC
            """,
            {
                "user_id": user_id
            }
        )

        rows = cursor.fetchall()

        income_list = []

        for row in rows:

            income_list.append(

                Income(

                    income_id=row[0],

                    user_id=row[1],

                    source=row[2],

                    amount=row[3],

                    income_date=row[4],

                    description=row[5]

                )

            )

        return income_list

    # --------------------------------------------------
    # Get Income By ID
    # --------------------------------------------------

    @staticmethod
    def get_income_by_id(income_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                income_id,
                user_id,
                source,
                amount,
                income_date,
                description
            FROM income
            WHERE income_id=:income_id
            """,
            {
                "income_id": income_id
            }
        )

        row = cursor.fetchone()

        if row is None:

            return None

        return Income(

            income_id=row[0],

            user_id=row[1],

            source=row[2],

            amount=row[3],

            income_date=row[4],

            description=row[5]

        )

    # --------------------------------------------------
    # Update Income
    # --------------------------------------------------

    @staticmethod
    def update_income(income: Income):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            UPDATE income
            SET
                source=:source,
                amount=:amount,
                income_date=:income_date,
                description=:description
            WHERE income_id=:income_id
            """,
            {
                "source": income.source,
                "amount": income.amount,
                "income_date": income.income_date,
                "description": income.description,
                "income_id": income.income_id
            }
        )

        OracleConnection.commit()

        return True

    # --------------------------------------------------
    # Delete Income
    # --------------------------------------------------

    @staticmethod
    def delete_income(income_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            DELETE FROM income
            WHERE income_id=:income_id
            """,
            {
                "income_id": income_id
            }
        )

        OracleConnection.commit()

        return True

    # --------------------------------------------------
    # Total Income
    # --------------------------------------------------

    @staticmethod
    def get_total_income(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT NVL(SUM(amount),0)
            FROM income
            WHERE user_id=:user_id
            """,
            {
                "user_id": user_id
            }
        )

        return cursor.fetchone()[0]

    # --------------------------------------------------
    # Monthly Income
    # --------------------------------------------------

    @staticmethod
    def get_monthly_income(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                TO_CHAR(income_date,'Mon'),
                SUM(amount)
            FROM income
            WHERE user_id=:user_id
            GROUP BY TO_CHAR(income_date,'Mon'),
                     EXTRACT(MONTH FROM income_date)
            ORDER BY EXTRACT(MONTH FROM income_date)
            """,
            {
                "user_id": user_id
            }
        )

        return cursor.fetchall()