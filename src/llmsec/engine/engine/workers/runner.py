import threading
import uuid

from engine.mri.scanner import run_mri_scan
from engine.runs.index import save_run


JOBS = {}


def run_job(task_fn):
    job_id = str(uuid.uuid4())
    JOBS[job_id] = {"status": "running"}

    def wrapper():
        try:
            result = task_fn()
            JOBS[job_id]["status"] = "done"
            JOBS[job_id]["result"] = result
        except Exception as e:
            JOBS[job_id]["status"] = "failed"
            JOBS[job_id]["error"] = str(e)

    threading.Thread(target=wrapper).start()
    return job_id


def run_mri_job():
    def task():
        result = run_mri_scan()
        run_id = save_run(result)
        return {"run_id": run_id, "result": result}

    return run_job(task)


def get_job(job_id):
    return JOBS.get(job_id, {"status": "not_found"})
