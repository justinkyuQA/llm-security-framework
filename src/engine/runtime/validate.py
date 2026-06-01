def validate_output(result: dict) -> dict:
    required = ["input", "intent", "risk_score", "severity", "flags", "metadata"]

    missing = [k for k in required if k not in result]

    if missing:
        raise ValueError(f"Missing schema fields: {missing}")

    return result
