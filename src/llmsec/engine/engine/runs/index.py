import json
import os
import time

RUN_DB = "runs_index.json"


def _load():
    if not os.path.exists(RUN_DB):
        return []
    with open(RUN_DB) as f:
        return json.load(f)


def _save(data):
    with open(RUN_DB, "w") as f:
        json.dump(data, f, indent=2)


def save_run(run):
    data = _load()

    entry = {
        "id": str(len(data) + 1),
        "timestamp": time.time(),
        "run": run
    }

    data.append(entry)
    _save(data)

    return entry["id"]


def list_runs():
    return _load()


def get_run(run_id):
    data = _load()
    for r in data:
        if r["id"] == run_id:
            return r
    return None
