def compute_drift(previous: dict, current: dict) -> dict:
    return {
        "risk_drift": current["average_risk"] - previous["average_risk"],
        "severity_shift": current["severity_distribution"]
    }
