"""
==========================================================
AI Financial Advisor
Oracle Database Connection
==========================================================
"""

import oracledb
from config import Config
class OracleConnection:
    """
    Singleton Oracle Database Connection
    """
    _connection = None

    @classmethod
    def get_connection(cls):
        """
        Returns Oracle database connection.
        Creates connection only if it doesn't already exist.
        """

        if cls._connection is None:

            try:

                cls._connection = oracledb.connect(
                    user=Config.DB_USER,
                    password=Config.DB_PASSWORD,
                    dsn=Config.ORACLE_DSN
                )

                print("✅ Oracle Database Connected Successfully")

            except oracledb.Error as error:

                print("❌ Database Connection Failed")
                print(error)

                raise

        return cls._connection

    @classmethod
    def get_cursor(cls):
        """
        Returns Oracle Cursor
        """

        connection = cls.get_connection()
        return connection.cursor()

    @classmethod
    def commit(cls):
        """
        Commit Transactions
        """

        if cls._connection:
            cls._connection.commit()

    @classmethod
    def rollback(cls):
        """
        Rollback Transactions
        """

        if cls._connection:
            cls._connection.rollback()

    @classmethod
    def close_connection(cls):
        """
        Close Oracle Connection
        """

        if cls._connection:

            cls._connection.close()
            cls._connection = None

            print("Database Connection Closed")
        # Compatibility alias
Database = OracleConnection
   