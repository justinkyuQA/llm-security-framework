import uuid
import threading

JOBS = {}


def submit(fn):
    job_id = str(uuid.uuid4())

    JOBS[job_id] = {
        "status": "running",
        "result": None
    }

    def runner():
        try:
            result = fn()
            JOBS[job_id]["result"] = result
            JOBS[job_id]["status"] = "done"
        except Exception as e:
            JOBS[job_id]["status"] = "error"
            JOBS[job_id]["result"] = str(e)

    threading.Thread(target=runner).start()

    return job_id


def get_job(job_id):
    return JOBS.get(job_id, {"status": "not_found"})
