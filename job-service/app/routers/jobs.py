from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session



from app.database import get_db
from app.models import Job
from app.schemas import JobCreate, JobOut

router = APIRouter(prefix="/jobs", tags=["Jobs"])

@router.post("/", response_model=JobOut)
def create_job(job: JobCreate, db: Session = Depends(get_db)):
    db_job = Job(**job.dict(), employer_id=1)  # MVP
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job


@router.get("/", response_model=list[JobOut])
def search_jobs(keyword: str | None = None, db: Session = Depends(get_db)):
    query = db.query(Job).filter(Job.is_active == True)
    if keyword:
        query = query.filter(Job.title.contains(keyword))
    return query.all()
