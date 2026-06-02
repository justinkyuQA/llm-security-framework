from engine.db.store import get_all
import json

def compute_trends():
    rows = get_all()

    risks = []
    timestamps = []

    for r in rows:
        metrics = json.loads(r[3])
        risks.append(metrics["average_risk"])
        timestamps.append(r[1])

    if not risks:
        return {}

    return {
        "runs": len(risks),
        "avg_risk_overall": sum(risks) / len(risks),
        "max_risk": max(risks),
        "min_risk": min(risks),
        "trend_direction": "up" if risks[-1] > risks[0] else "down"
    }
