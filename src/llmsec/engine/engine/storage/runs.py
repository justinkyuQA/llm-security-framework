import os
import json

RUN_DIR = "data/runs"
os.makedirs(RUN_DIR, exist_ok=True)


def save_run(run_id, data):
    path = os.path.join(RUN_DIR, f"{run_id}.json")
    with open(path, "w") as f:
        json.dump(data, f)


def load_run(run_id):
    path = os.path.join(RUN_DIR, f"{run_id}.json")
    if not os.path.exists(path):
        return None
    with open(path) as f:
        return json.load(f)


def list_runs():
    out = []
    for f in os.listdir(RUN_DIR):
        if f.endswith(".json"):
            with open(os.path.join(RUN_DIR, f)) as fp:
                out.append(json.load(fp))
    return out
