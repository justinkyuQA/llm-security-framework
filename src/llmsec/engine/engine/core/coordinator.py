import time
from engine.core.queue import claim_task, complete_task, fail_task
from engine.core.pipeline import run_pipeline
from engine.core.registry import prune_dead


def run_coordinator():
    print("[coordinator] started")

    while True:
        prune_dead()

        task, path = claim_task()

        if not task:
            time.sleep(1)
            continue

        try:
            print(f"[coordinator] running task {task['id']}")
            result = run_pipeline()
            complete_task(path, {"run_id": result})

        except Exception as e:
            print(f"[coordinator] failed task {task['id']}: {e}")
            fail_task(path, e)
