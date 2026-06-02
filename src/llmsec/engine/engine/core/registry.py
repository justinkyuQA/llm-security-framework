import os
import json
import time
import uuid

WORKER_DIR = "data/workers"
os.makedirs(WORKER_DIR, exist_ok=True)


def register_worker():
    worker_id = str(uuid.uuid4())

    worker = {
        "id": worker_id,
        "last_heartbeat": time.time(),
        "status": "alive"
    }

    with open(f"{WORKER_DIR}/{worker_id}.json", "w") as f:
        json.dump(worker, f)

    return worker_id


def heartbeat(worker_id):
    path = f"{WORKER_DIR}/{worker_id}.json"
    if not os.path.exists(path):
        return

    with open(path) as f:
        worker = json.load(f)

    worker["last_heartbeat"] = time.time()
    worker["status"] = "alive"

    with open(path, "w") as f:
        json.dump(worker, f)


def list_workers():
    out = []
    for f in os.listdir(WORKER_DIR):
        with open(f"{WORKER_DIR}/{f}") as fp:
            out.append(json.load(fp))
    return out


def prune_dead(timeout=10):
    now = time.time()
    for f in os.listdir(WORKER_DIR):
        path = f"{WORKER_DIR}/{f}"
        with open(path) as fp:
            worker = json.load(fp)

        if now - worker["last_heartbeat"] > timeout:
            worker["status"] = "dead"
            with open(path, "w") as fp:
                json.dump(worker, fp)
