from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import JobApplication
from app.schemas import ApplyJob, ApplicationOut

router = APIRouter(prefix="/applications", tags=["Applications"])

@router.post("/{job_id}", response_model=ApplicationOut)
def apply_job(
    job_id: int,
    body: ApplyJob,
    db: Session = Depends(get_db)
):
    app = JobApplication(
        job_id=job_id,
        jobseeker_id=1,  # MVP
        resume_id=body.resume_id
    )
    db.add(app)
    db.commit()
    db.refresh(app)
    return app


@router.put("/{app_id}")
def update_status(
    app_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    app = db.query(JobApplication).get(app_id)
    app.status = status
    db.commit()
    return {"message": "updated"}
