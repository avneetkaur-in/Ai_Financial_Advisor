"""
==========================================================
AI Financial Advisor
Profile Model
==========================================================
"""

from dataclasses import dataclass


@dataclass
class Profile:
    """
    User Profile Model
    """

    user_id: int = None

    full_name: str = ""

    email: str = ""

    phone: str = ""

    gender: str = ""

    date_of_birth: str = ""

    occupation: str = ""

    annual_income: float = 0.0

    city: str = ""

    state: str = ""

    country: str = ""

    profile_image: str = "default.png"

    def to_dict(self):

        return {

            "user_id": self.user_id,

            "full_name": self.full_name,

            "email": self.email,

            "phone": self.phone,

            "gender": self.gender,

            "date_of_birth": self.date_of_birth,

            "occupation": self.occupation,

            "annual_income": self.annual_income,

            "city": self.city,

            "state": self.state,

            "country": self.country,

            "profile_image": self.profile_image

        }

    @classmethod
    def from_dict(cls, data):

        return cls(

            user_id=data.get("user_id"),

            full_name=data.get("full_name"),

            email=data.get("email"),

            phone=data.get("phone"),

            gender=data.get("gender"),

            date_of_birth=data.get("date_of_birth"),

            occupation=data.get("occupation"),

            annual_income=data.get("annual_income"),

            city=data.get("city"),

            state=data.get("state"),

            country=data.get("country"),

            profile_image=data.get("profile_image")

        )

    def __repr__(self):

        return (

            f"Profile("
            f"user_id={self.user_id}, "
            f"name='{self.full_name}', "
            f"email='{self.email}')"

        )