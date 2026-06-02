import time
import uuid

LEASE_TIME = 30  # seconds


def lease_task(task):
    task["lease_id"] = str(uuid.uuid4())
    task["leased_at"] = time.time()
    task["status"] = "leased"
    return task


def is_lease_expired(task):
    if "leased_at" not in task:
        return False
    return (time.time() - task["leased_at"]) > LEASE_TIME
