import time
from typing import Annotated

from fastapi import BackgroundTasks, Depends, FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class JobCreate(BaseModel):
    title: str = Field(min_length=3)
    city: str | None = None


class JobResponse(BaseModel):
    id: int
    title: str
    city: str | None = None


def get_paging(page: int = 1, size: int = 10) -> dict:
    return {"page": page, "size": size}


def notify_job(title: str) -> None:
    time.sleep(3)  # pretend to send a slow email
    print(f"new job: {title}")


@app.get("/jobs")
async def list_jobs(paging: Annotated[dict, Depends(get_paging)]):
    return paging


@app.get("/jobs/{job_id}")
async def get_job(job_id: int, city: str | None = None):
    return {"job_id": job_id, "city": city}


@app.post("/jobs", status_code=201)
async def create_job(job: JobCreate, tasks: BackgroundTasks) -> JobResponse:
    tasks.add_task(notify_job, job.title)
    return JobResponse(id=1, title=job.title, city=job.city)
