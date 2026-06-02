import uuid
import time
import threading

JOBS = {}


def create_job(fn, *args, **kwargs):
    job_id = str(uuid.uuid4())

    JOBS[job_id] = {
        "status": "queued",
        "result": None,
        "created_at": time.time()
    }

    def runner():
        JOBS[job_id]["status"] = "running"
        try:
            result = fn(*args, **kwargs)
            JOBS[job_id]["result"] = result
            JOBS[job_id]["status"] = "done"
        except Exception as e:
            JOBS[job_id]["status"] = "error"
            JOBS[job_id]["result"] = str(e)

    threading.Thread(target=runner, daemon=True).start()

    return job_id


def get_job(job_id):
    return JOBS.get(job_id, {"status": "not_found"})
