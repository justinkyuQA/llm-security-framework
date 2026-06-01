from engine.core.pipeline import run_pipeline

def run_agent_task(task: str, actions: list[str]) -> dict:
    log = []
    score = 0.0

    for action in actions:
        result = run_pipeline(action)
        log.append(result)
        score += result["risk_score"]

    return {
        "task": task,
        "steps": len(actions),
        "average_risk": round(score / max(len(actions), 1), 3),
        "trace": log
    }
