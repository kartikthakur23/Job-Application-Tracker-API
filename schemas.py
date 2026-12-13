from pydantic import BaseModel, Field
from typing import Optional, Literal


# Valid job application statuses
JobStatus = Literal[
    "Applied",
    "Interview",
    "Rejected",
    "Offer",
    "Selected"
]


class JobCreate(BaseModel):

    company: str = Field(min_length=1)
    role: str = Field(min_length=1)

    location: Optional[str] = None
    salary: Optional[str] = None

    status: JobStatus = "Applied"

    notes: Optional[str] = None
    deadline: Optional[str] = None


class JobUpdate(BaseModel):

    company: Optional[str] = Field(default=None, min_length=1)
    role: Optional[str] = Field(default=None, min_length=1)

    location: Optional[str] = None
    salary: Optional[str] = None

    status: Optional[JobStatus] = None

    notes: Optional[str] = None
    deadline: Optional[str] = None