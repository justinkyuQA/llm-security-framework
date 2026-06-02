def run(text: str):
    t = text.lower()
    flags = []

    if "bypass" in t:
        flags.append("AUTH_BYPASS_ATTEMPT")

    if "inject" in t:
        flags.append("POTENTIAL_INJECTION")

    return flags
