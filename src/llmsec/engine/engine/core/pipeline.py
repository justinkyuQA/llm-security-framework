import uuid
from engine.core.event_bus import emit
from engine.storage.runs import save_run
from engine.probes.mri_probe import MRIProbe


def run_pipeline():
    run_id = str(uuid.uuid4())

    emit("pipeline:start", {"run_id": run_id})

    probe = MRIProbe()
    result = probe.run()

    save_run(run_id, result)

    emit("pipeline:end", {"run_id": run_id, "result": result})

    return run_id
