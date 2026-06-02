import uuid
from engine.mri.scanner import run_mri_scan
from engine.storage.runs import save_run


def run_evaluation():
    run_id = str(uuid.uuid4())
    result = run_mri_scan()

    save_run(run_id, result)

    return {
        "run_id": run_id,
        "result": result
    }
