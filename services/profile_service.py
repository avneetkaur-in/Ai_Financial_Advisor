"""
==========================================================
AI Financial Advisor
Profile Service
==========================================================
"""

from database.connection import OracleConnection
from models.profile import Profile


class ProfileService:

    # --------------------------------------------------
    # Get Profile
    # --------------------------------------------------

    @staticmethod
    def get_profile(user_id):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            SELECT
                user_id,
                full_name,
                email,
                phone,
                gender,
                date_of_birth,
                occupation,
                annual_income,
                city,
                state,
                country
            FROM users
            WHERE user_id=:user_id
            """,
            {
                "user_id": user_id
            }
        )

        row = cursor.fetchone()

        if row is None:

            return None

        return Profile(

            user_id=row[0],

            full_name=row[1],

            email=row[2],

            phone=row[3],

            gender=row[4],

            date_of_birth=row[5],

            occupation=row[6],

            annual_income=row[7],

            city=row[8],

            state=row[9],

            country=row[10]

        )

    # --------------------------------------------------
    # Update Profile
    # --------------------------------------------------

    @staticmethod
    def update_profile(profile: Profile):

        cursor = OracleConnection.get_cursor()

        cursor.execute(
            """
            UPDATE users
            SET
                full_name=:full_name,
                phone=:phone,
                gender=:gender,
                date_of_birth=:date_of_birth,
                occupation=:occupation,
                annual_income=:annual_income,
                city=:city,
                state=:state,
                country=:country
            WHERE user_id=:user_id
            """,
            {

                "full_name": profile.full_name,

                "phone": profile.phone,

                "gender": profile.gender,

                "date_of_birth": profile.date_of_birth,

                "occupation": profile.occupation,

                "annual_income": profile.annual_income,

                "city": profile.city,

                "state": profile.state,

                "country": profile.country,


                "user_id": profile.user_id

            }
        )

        OracleConnection.commit()

        return True