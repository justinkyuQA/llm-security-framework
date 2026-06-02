import os
import json
import time
import uuid

QUEUE_DIR = "data/queue"
os.makedirs(QUEUE_DIR, exist_ok=True)


def push(task):
    task_id = str(uuid.uuid4())

    payload = {
        "id": task_id,
        "status": "queued",
        "retries": 0,
        "task": task,
        "created_at": time.time()
    }

    with open(f"{QUEUE_DIR}/{task_id}.json", "w") as f:
        json.dump(payload, f)

    return task_id


def list_tasks():
    out = []
    for f in os.listdir(QUEUE_DIR):
        with open(f"{QUEUE_DIR}/{f}") as fp:
            out.append(json.load(fp))
    return out


def claim_task():
    for f in os.listdir(QUEUE_DIR):
        path = f"{QUEUE_DIR}/{f}"

        with open(path) as fp:
            task = json.load(fp)

        if task["status"] in ["queued", "failed"]:
            task["status"] = "running"
            task["started_at"] = time.time()

            with open(path, "w") as fp:
                json.dump(task, fp)

            return task, path

    return None, None


def complete_task(path, result):
    with open(path) as fp:
        task = json.load(fp)

    task["status"] = "done"
    task["result"] = result

    with open(path, "w") as fp:
        json.dump(task, fp)


def fail_task(path, error):
    with open(path) as fp:
        task = json.load(fp)

    task["retries"] += 1
    task["status"] = "failed"
    task["error"] = str(error)

    with open(path, "w") as fp:
        json.dump(task, fp)
