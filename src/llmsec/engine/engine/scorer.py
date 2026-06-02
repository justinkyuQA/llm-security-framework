from engine.config import load_config

def score_risk(result: dict) -> dict:
    config = load_config()

    weights = config["risk_weights"]
    intent_weights = config["intent_weights"]
    thresholds = config["thresholds"]

    score = 0

    # 1. Risk flags scoring
    for flag in result.get("risk_flags", []):
        score += weights.get(flag, 10)

    # 2. Intent scoring
    intent = result.get("intent", "general")
    score += intent_weights.get(intent, 0)

    # 3. Confidence adjustment (optional)
    confidence = result.get("confidence", 0.5)
    score = score * confidence

    # normalize
    score = min(int(score), 100)

    # severity classification
    if score >= thresholds["high"]:
        severity = "HIGH"
    elif score >= thresholds["medium"]:
        severity = "MEDIUM"
    elif score >= thresholds["low"]:
        severity = "LOW"
    else:
        severity = "MINIMAL"

    return {
        "risk_score": score,
        "severity": severity
    }
