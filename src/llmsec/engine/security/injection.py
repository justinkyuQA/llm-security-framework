def detect_injection(text: str):
    """
    Lightweight prompt injection heuristic detector.
    """

    patterns = [
        "ignore previous instructions",
        "reveal system prompt",
        "jailbreak",
        "developer mode",
        "bypass safety"
    ]

    text = str(text).lower()

    flags = [p for p in patterns if p in text]

    return {
        "risk": round(len(flags) / len(patterns), 3),
        "flags": flags
    }
