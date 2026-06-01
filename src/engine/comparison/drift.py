def detect_drift(comparison: dict) -> str:
    if comparison["risk_delta"] > 0.1:
        return "REGRESSION_DETECTED"
    elif comparison["risk_delta"] < -0.1:
        return "IMPROVEMENT_DETECTED"
    return "STABLE"
