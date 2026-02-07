from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey

from app.database import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    location = Column(String)
    contract_type = Column(String)
    experience_level = Column(String)
    salary = Column(String)
    employer_id = Column(Integer, nullable=False)
    is_active = Column(Boolean, default=True)


class JobApplication(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id"))
    jobseeker_id = Column(Integer)
    resume_id = Column(Integer)
    status = Column(String, default="PENDING")
