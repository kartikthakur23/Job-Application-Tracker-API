from sqlalchemy import Column, Integer, String
from database import Base

class Job(Base):

    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)

    company = Column(String, nullable=False)

    role = Column(String, nullable=False)

    location = Column(String)

    salary = Column(String)

    status = Column(String, default="Applied")

    notes = Column(String)

    deadline = Column(String)