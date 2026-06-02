import uuid
from datetime import datetime

from engine.benchmarks.runner import run_benchmark
from engine.benchmarks.metrics import summarize
from engine.db.store import save_experiment


def run_experiment(dataset_path: str) -> dict:
    run_id = str(uuid.uuid4())[:8]

    results = run_benchmark(dataset_path)
    metrics = summarize(results)

    exp = {
        "run_id": run_id,
        "timestamp": datetime.utcnow().isoformat(),
        "dataset": dataset_path,
        "metrics": metrics,
        "results": results
    }

    save_experiment(exp)
    return exp
