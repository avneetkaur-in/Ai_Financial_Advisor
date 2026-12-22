"""
==========================================================
AI Financial Advisor
Report Model
==========================================================
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Report:
    """
    Report Model
    """

    report_id: int = None

    user_id: int = None

    report_type: str = ""

    file_name: str = ""

    file_path: str = ""

    generated_at: datetime = None

    status: str = "Generated"

    def to_dict(self):

        return {

            "report_id": self.report_id,

            "user_id": self.user_id,

            "report_type": self.report_type,

            "file_name": self.file_name,

            "file_path": self.file_path,

            "generated_at": self.generated_at,

            "status": self.status

        }

    @classmethod
    def from_dict(cls, data):

        return cls(

            report_id=data.get("report_id"),

            user_id=data.get("user_id"),

            report_type=data.get("report_type"),

            file_name=data.get("file_name"),

            file_path=data.get("file_path"),

            generated_at=data.get("generated_at"),

            status=data.get("status")

        )

    def __repr__(self):

        return (

            f"Report("
            f"id={self.report_id}, "
            f"type='{self.report_type}', "
            f"file='{self.file_name}')"

        )