from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import engine, Base, get_db
import models
from schemas import JobCreate, JobUpdate

app = FastAPI()

# Create database tables
Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "Job Application Tracker API is running"
    }

# Create a new job
@app.post("/jobs")
def create_job(job: JobCreate, db: Session = Depends(get_db)):

    new_job = models.Job(
        company=job.company,
        role=job.role,
        location=job.location,
        salary=job.salary,
        status=job.status,
        notes=job.notes,
        deadline=job.deadline
    )

    db.add(new_job)

    db.commit()

    db.refresh(new_job)

    return new_job


@app.get("/jobs")
def get_all_jobs(
    status: str = None,
    company: str = None,
    role: str = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):

    query = db.query(models.Job)

    # Filter by status
    if status:
        query = query.filter(
            models.Job.status == status
        )

    # Search by company name
    if company:
        query = query.filter(
            models.Job.company.ilike(f"%{company}%")
        )

    # Search by job role
    if role:
        query = query.filter(
            models.Job.role.ilike(f"%{role}%")
        )

    # Pagination
    jobs = query.offset(skip).limit(limit).all()

    return jobs

# Get a specific job by ID
@app.get("/jobs/{job_id}")
def get_job(job_id: int, db: Session = Depends(get_db)):

    job = db.query(models.Job).filter(
        models.Job.id == job_id
    ).first()

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return job

# Update an existing job
@app.put("/jobs/{job_id}")
def update_job(
    job_id: int,
    job: JobUpdate,
    db: Session = Depends(get_db)
):

    existing_job = db.query(models.Job).filter(
        models.Job.id == job_id
    ).first()

    if existing_job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    update_data = job.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(existing_job, key, value)

    db.commit()

    db.refresh(existing_job)

    return existing_job

# Partially update a job
@app.patch("/jobs/{job_id}")
def partial_update_job(
    job_id: int,
    job: JobUpdate,
    db: Session = Depends(get_db)
):

    existing_job = db.query(models.Job).filter(
        models.Job.id == job_id
    ).first()

    if existing_job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    update_data = job.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(existing_job, key, value)

    db.commit()

    db.refresh(existing_job)

    return existing_job

@app.delete("/jobs/{job_id}")
def delete_job(job_id: int, db: Session = Depends(get_db)):

    existing_job = db.query(models.Job).filter(
        models.Job.id == job_id
    ).first()

    if existing_job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    db.delete(existing_job)

    db.commit()

    return {
        "message": f"Job application with ID {job_id} deleted successfully"
    }


