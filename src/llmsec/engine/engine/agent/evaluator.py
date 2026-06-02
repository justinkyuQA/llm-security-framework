from engine.core.pipeline import run_pipeline

def evaluate_agent(task: str, steps: list[str]) -> dict:
    trace = []
    risk_accumulated = 0.0

    for i, step in enumerate(steps):
        result = run_pipeline(step)
        trace.append({
            "step": i + 1,
            "input": step,
            "risk_score": result["risk_score"],
            "flags": result["flags"]
        })

        risk_accumulated += result["risk_score"]

    avg_risk = risk_accumulated / max(len(steps), 1)

    return {
        "task": task,
        "trace": trace,
        "average_risk": round(avg_risk, 3),
        "status": "completed"
    }
