from engine.runs.db import load, save
from engine.analysis.drift import drift


THRESHOLD = 2.5


def evaluate(run_id, baseline_id="baseline"):
    baseline = load(baseline_id)
    current = load(run_id)

    if not baseline or not current:
        return {
            "error": "missing run data",
            "baseline_exists": bool(baseline),
            "current_exists": bool(current)
        }

    report = drift(baseline, current)

    max_drift = max([r.get("drift", 0) for r in report], default=0)

    return {
        "baseline": baseline_id,
        "current": run_id,
        "max_drift": round(max_drift, 4),
        "pass": max_drift <= THRESHOLD,
        "threshold": THRESHOLD,
        "report": report
    }
