import os
import json
import uuid

JOB_DIR = "data/jobs"
os.makedirs(JOB_DIR, exist_ok=True)


def create_job(payload):
    job_id = str(uuid.uuid4())

    job = {
        "id": job_id,
        "status": "queued",
        "payload": payload
    }

    with open(f"{JOB_DIR}/{job_id}.json", "w") as f:
        json.dump(job, f)

    return job_id


def get_job(job_id):
    path = f"{JOB_DIR}/{job_id}.json"
    if not os.path.exists(path):
        return None

    with open(path) as f:
        return json.load(f)


def update_job(job_id, updates):
    job = get_job(job_id)
    if not job:
        return None

    job.update(updates)

    with open(f"{JOB_DIR}/{job_id}.json", "w") as f:
        json.dump(job, f)

    return job
