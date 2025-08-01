import asyncio
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid
import random

app = FastAPI()

class Job(BaseModel):
    command: str
    worker: str = None

job_queue = []
job_results = {}

@app.post("/submit")
async def submit_job(job: Job):
    job_id = str(uuid.uuid4())
    job_results[job_id] = {"status": "queued", "result": None}
    job_queue.append((job_id, job))
    return {"job_id": job_id}

@app.get("/status/{job_id}")
async def job_status(job_id: str):
    return job_results.get(job_id, {"error": "Job not found"})

@app.get("/next")
async def get_next_job(worker_id: str):
    for i, (job_id, job) in enumerate(job_queue):
        if job.worker is None:
            job.worker = worker_id
            job_results[job_id]["status"] = "in_progress"
            job_queue.pop(i)
            return {"job_id": job_id, "command": job.command}
    raise HTTPException(status_code=404, detail="No jobs available")

@app.post("/report/{job_id}")
async def report_result(job_id: str, result: str):
    if job_id in job_results:
        job_results[job_id]["status"] = "done"
        job_results[job_id]["result"] = result
        return {"status": "recorded"}
    raise HTTPException(status_code=404, detail="Job ID not found")
