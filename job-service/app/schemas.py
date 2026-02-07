from pydantic import BaseModel

class JobCreate(BaseModel):
    title: str
    description: str
    location: str | None = None
    contract_type: str | None = None
    experience_level: str | None = None
    salary: str | None = None

class JobOut(JobCreate):
    id: int
    is_active: bool

    class Config:
        orm_mode = True


class ApplyJob(BaseModel):
    resume_id: int

class ApplicationOut(BaseModel):
    id: int
    status: str

    class Config:
        orm_mode = True
