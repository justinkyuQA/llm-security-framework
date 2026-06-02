import json
import os
from datetime import datetime

BENCH_DIR = "data/benchmarks"


def save_run(name, report):
    os.makedirs(BENCH_DIR, exist_ok=True)

    path = f"{BENCH_DIR}/{name}.json"

    payload = {
        "timestamp": datetime.utcnow().isoformat(),
        "report": report
    }

    with open(path, "w") as f:
        json.dump(payload, f, indent=2)

    return path


def load_run(name):
    path = f"{BENCH_DIR}/{name}.json"
    with open(path) as f:
        return json.load(f)


def diff_runs(a, b):
    va = a["report"]["profile"]
    vb = b["report"]["profile"]

    return {k: vb.get(k, 0) - va.get(k, 0) for k in va}
