from engine.drift.tracker import compute_drift

def compare_runs(prev, current):
    return compute_drift(prev["metrics"], current["metrics"])
