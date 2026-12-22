"""
==========================================================
AI Financial Advisor
Investment Service
==========================================================
"""

from models.investment import Investment
from database.connection import OracleConnection


class InvestmentService:

    # --------------------------------------------------
    # Add Investment
    # --------------------------------------------------

    @staticmethod
    def add_investment(investment: Investment):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            INSERT INTO investment
            (
                user_id,
                investment_type,
                investment_name,
                amount,
                current_value,
                investment_date,
                description
            )
            VALUES
            (
                :user_id,
                :investment_type,
                :investment_name,
                :amount,
                :current_value,
                :investment_date,
                :description
            )
            """,
            {
                "user_id": investment.user_id,
                "investment_type": investment.investment_type,
                "investment_name": investment.investment_name,
                "amount": investment.amount,
                "current_value": investment.current_value,
                "investment_date": investment.investment_date,
                "description": investment.description
            }
        )

        OracleConnection.commit()

        return True

    # --------------------------------------------------
    # Get All Investments
    # --------------------------------------------------

    @staticmethod
    def get_all_investments(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                investment_id,
                user_id,
                investment_type,
                investment_name,
                amount,
                current_value,
                investment_date,
                description
            FROM investment
            WHERE user_id=:user_id
            ORDER BY investment_date DESC
            """,
            {
                "user_id": user_id
            }
        )

        rows = cursor.fetchall()

        investments = []

        for row in rows:

            investments.append(

                Investment(

                    investment_id=row[0],

                    user_id=row[1],

                    investment_type=row[2],

                    investment_name=row[3],

                    amount=row[4],

                    current_value=row[5],

                    investment_date=row[6],

                    description=row[7]

                )

            )

        return investments

    # --------------------------------------------------
    # Get Investment By ID
    # --------------------------------------------------

    @staticmethod
    def get_investment_by_id(investment_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                investment_id,
                user_id,
                investment_type,
                investment_name,
                amount,
                current_value,
                investment_date,
                description
            FROM investment
            WHERE investment_id=:investment_id
            """,
            {
                "investment_id": investment_id
            }
        )

        row = cursor.fetchone()

        if row is None:

            return None

        return Investment(

            investment_id=row[0],

            user_id=row[1],

            investment_type=row[2],

            investment_name=row[3],

            amount=row[4],

            current_value=row[5],

            investment_date=row[6],

            description=row[7]

        )

    # --------------------------------------------------
    # Update Investment
    # --------------------------------------------------

    @staticmethod
    def update_investment(investment: Investment):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            UPDATE investment
            SET
                investment_type=:investment_type,
                investment_name=:investment_name,
                amount=:amount,
                current_value=:current_value,
                investment_date=:investment_date,
                description=:description
            WHERE investment_id=:investment_id
            """,
            {
                "investment_type": investment.investment_type,
                "investment_name": investment.investment_name,
                "amount": investment.amount,
                "current_value": investment.current_value,
                "investment_date": investment.investment_date,
                "description": investment.description,
                "investment_id": investment.investment_id
            }
        )

        OracleConnection.commit()

        return True

    # --------------------------------------------------
    # Delete Investment
    # --------------------------------------------------

    @staticmethod
    def delete_investment(investment_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            DELETE FROM investment
            WHERE investment_id=:investment_id
            """,
            {
                "investment_id": investment_id
            }
        )

        OracleConnection.commit()

        return True

    # --------------------------------------------------
    # Total Invested Amount
    # --------------------------------------------------

    @staticmethod
    def get_total_invested(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT NVL(SUM(amount),0)
            FROM investment
            WHERE user_id=:user_id
            """,
            {
                "user_id": user_id
            }
        )

        return cursor.fetchone()[0]

    # --------------------------------------------------
    # Current Portfolio Value
    # --------------------------------------------------

    @staticmethod
    def get_current_portfolio_value(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT NVL(SUM(current_value),0)
            FROM investment
            WHERE user_id=:user_id
            """,
            {
                "user_id": user_id
            }
        )

        return cursor.fetchone()[0]

    # --------------------------------------------------
    # Total Profit / Loss
    # --------------------------------------------------

    @staticmethod
    def get_total_profit_loss(user_id):

        invested = InvestmentService.get_total_invested(user_id)

        current = InvestmentService.get_current_portfolio_value(user_id)

        return current - invested

    # --------------------------------------------------
    # Dashboard Summary
    # --------------------------------------------------

    @staticmethod
    def get_dashboard_summary(user_id):

        invested = InvestmentService.get_total_invested(user_id)

        current = InvestmentService.get_current_portfolio_value(user_id)

        profit = current - invested

        percentage = 0

        if invested > 0:

            percentage = round((profit / invested) * 100, 2)

        return {

            "invested": invested,

            "current": current,

            "profit": profit,

            "percentage": percentage

        }