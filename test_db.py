from database.connection import OracleConnection

try:
    conn = OracleConnection.get_connection()
    print("Database Connected Successfully")

except Exception as e:
    print(e)