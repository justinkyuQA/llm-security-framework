from engine.interpretation.analyze import analyze
from engine.scoring.scorer import score_risk
from engine.runtime.validate import validate_output
from engine.sdk.registry import run_all


def run_pipeline(text: str) -> dict:
    base = analyze(text)

    flags = run_all(text)  # SDK plugins now primary
    risk = score_risk(base, flags)

    result = {
        "input": text,
        "intent": base.get("intent", "unknown"),
        "risk_score": risk["score"],
        "severity": risk["severity"],
        "flags": flags,
        "metadata": base.get("metadata", {})
    }

    return validate_output(result)
