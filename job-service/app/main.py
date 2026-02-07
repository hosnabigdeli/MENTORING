from fastapi import FastAPI
from app.database import Base, engine
from app.routers import jobs, applications

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Job Service")

app.include_router(jobs.router)
app.include_router(applications.router)
