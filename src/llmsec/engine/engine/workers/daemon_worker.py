import time
from engine.core.registry import register_worker, heartbeat
from engine.core.queue import claim_task, complete_task, fail_task
from engine.core.pipeline import run_pipeline


def run_worker():
    worker_id = register_worker()
    print(f"[worker] started {worker_id}")

    while True:
        heartbeat(worker_id)

        task, path = claim_task()

        if not task:
            time.sleep(1)
            continue

        try:
            print(f"[worker] executing {task['id']}")
            result = run_pipeline()
            complete_task(path, {"run_id": result})

        except Exception as e:
            fail_task(path, e)


if __name__ == "__main__":
    run_worker()
