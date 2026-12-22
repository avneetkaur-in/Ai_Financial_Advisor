from database.connection import OracleConnection
from utils.security import Security
from models.user import User


class AuthService:

    # --------------------------------------------------
    # Register User
    # --------------------------------------------------

    @staticmethod
    def register_user(user: User):

        cursor = OracleConnection.get_cursor()

        # Check Email
        cursor.execute(
            """
            SELECT COUNT(*)
            FROM users
            WHERE email = :email
            """,
            {"email": user.email}
        )

        count = cursor.fetchone()[0]

        if count > 0:
            return False, "Email already exists."

        # Insert User
        hashed_password = Security.hash_password(user.password_hash)

        cursor.execute(
            """
            INSERT INTO users
            (
                full_name,
                email,
                phone,
                password_hash,
                account_status
            )
            VALUES
            (
                :full_name,
                :email,
                :phone,
                :password_hash,
                'ACTIVE'
            )
            """,
            {
                "full_name": user.full_name,
                "email": user.email,
                "phone": user.phone,
                "password_hash": hashed_password
            }
        )

        OracleConnection.commit()

        return True, "Registration Successful."

    # --------------------------------------------------
    # Login User
    # --------------------------------------------------

    @staticmethod
    def login_user(email, password):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                user_id,
                full_name,
                email,
                phone,
                password_hash,
                created_at,
                account_status
            FROM users
            WHERE email=:email
            """,
            {"email": email}
        )

        row = cursor.fetchone()

        if row is None:
            return False, "Invalid Email."

        if row[6] != "ACTIVE":
            return False, "Account Disabled."

        if not Security.verify_password(password, row[4]):
            return False, "Incorrect Password."

        user = User(
            user_id=row[0],
            full_name=row[1],
            email=row[2],
            phone=row[3],
            password_hash=row[4],
            created_at=row[5],
            account_status=row[6]
        )

        return True, user

    # --------------------------------------------------
    # Get User By ID
    # --------------------------------------------------

    @staticmethod
    def get_user(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                user_id,
                full_name,
                email,
                phone,
                password_hash,
                created_at,
                account_status
            FROM users
            WHERE user_id=:user_id
            """,
            {"user_id": user_id}
        )

        row = cursor.fetchone()

        if row is None:
            return None

        return User(
            user_id=row[0],
            full_name=row[1],
            email=row[2],
            phone=row[3],
            password_hash=row[4],
            created_at=row[5],
            account_status=row[6]
        )