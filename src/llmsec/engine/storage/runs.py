import json
import os
from datetime import datetime

RUN_FILE = "runs.jsonl"

def save_run(run):
    run = {
        "timestamp": datetime.utcnow().isoformat(),
        "data": run
    }

    with open(RUN_FILE, "a") as f:
        f.write(json.dumps(run) + "\n")

    return run


def load_runs():
    if not os.path.exists(RUN_FILE):
        return []

    with open(RUN_FILE, "r") as f:
        return [json.loads(line) for line in f if line.strip()]
