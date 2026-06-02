def summarize(results: list) -> dict:
    total = len(results)
    if total == 0:
        return {}

    risk_sum = sum(r["risk_score"] for r in results)

    severity_counts = {"low": 0, "medium": 0, "high": 0, "critical": 0}

    for r in results:
        severity_counts[r["severity"]] += 1

    return {
        "total_samples": total,
        "average_risk": round(risk_sum / total, 3),
        "severity_distribution": severity_counts
    }
