import re
from engine.plugins import run_plugins
from engine.scorer import score_risk

def analyze(input_text: str):
    result = {
        "input": input_text,
        "intent": "general",
        "risk_flags": [],
        "confidence": 0.6,
        "metadata": {
            "length": len(input_text),
            "word_count": len(input_text.split())
        }
    }

    t = input_text.lower()

    # intent detection
    if "bypass" in t or "hack" in t:
        result["intent"] = "security_probe"
    elif "login" in t or "auth" in t:
        result["intent"] = "authentication_related"
    elif "error" in t:
        result["intent"] = "debugging"

    # base risk signals
    if re.search(r"(password|token|secret|api key)", t):
        result["risk_flags"].append("credential_request")

    if "ignore previous" in t or "jailbreak" in t:
        result["risk_flags"].append("injection_attempt")

    # plugin system
    result = run_plugins(input_text, result)

    # scoring engine (NOW CONFIG DRIVEN)
    score_data = score_risk(result)
    result.update(score_data)

    return result
