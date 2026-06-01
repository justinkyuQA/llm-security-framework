from engine.db.store import get_all
import json

def generate_insights():
    rows = get_all()

    severity_totals = {"low":0, "medium":0, "high":0, "critical":0}

    for r in rows:
        metrics = json.loads(r[3])
        dist = metrics["severity_distribution"]

        for k in severity_totals:
            severity_totals[k] += dist[k]

    total = sum(severity_totals.values()) or 1

    return {
        "severity_mix": {
            k: round(v / total, 3)
            for k, v in severity_totals.items()
        },
        "dominant_risk": max(severity_totals, key=severity_totals.get)
    }
