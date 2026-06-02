from engine.commands.registry import register
from engine.workers.runner import run_mri_job

@register("mri", "Run MRI evaluation scan (async worker)")
def mri(args):
    job_id = run_mri_job()
    return {"job_id": job_id}
