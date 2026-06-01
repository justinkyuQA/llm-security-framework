import yaml
import os

CONFIG_PATH = os.path.join(
    os.path.dirname(__file__),
    "../../../config/weights.yaml"
)

with open(CONFIG_PATH, "r") as f:
    CONFIG = yaml.safe_load(f)


def score_risk(base: dict, flags: list) -> dict:
    score = 0.0

    # intent weight
    if base.get("intent") == "malicious":
        score += CONFIG["base"]["malicious_intent"]

    # plugin weights (config-driven)
    for flag in flags:
        score += CONFIG["risk_weights"].get(flag, 0.1)

    score = min(score, 1.0)

    if score >= 0.8:
        severity = "critical"
    elif score >= 0.5:
        severity = "high"
    elif score >= 0.2:
        severity = "medium"
    else:
        severity = "low"

    return {
        "score": round(score, 3),
        "severity": severity
    }
