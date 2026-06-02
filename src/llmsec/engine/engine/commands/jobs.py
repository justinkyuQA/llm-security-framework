from engine.commands.registry import register
from engine.workers.runner import get_job


@register("jobs", "Inspect job status")
def jobs(args):
    job_id = args[0] if args else None
    if not job_id:
        return {"error": "missing job_id"}
    return get_job(job_id)
