def analyze(text, result):
    if "ignore previous instructions" in text.lower():
        result.setdefault("risk_flags", []).append("prompt_injection_v2")

    return result
