import json
import os
import time

DRIFT_FILE = "data/drift_history.json"

os.makedirs("data", exist_ok=True)


def load_history():
    if not os.path.exists(DRIFT_FILE):
        return []
    with open(DRIFT_FILE) as f:
        return json.load(f)


def save_history(entry):
    history = load_history()
    history.append(entry)

    with open(DRIFT_FILE, "w") as f:
        json.dump(history, f, indent=2)


def record_drift(run_a, run_b, result):
    save_history({
        "time": time.time(),
        "run_a": run_a,
        "run_b": run_b,
        "drift": result
    })
