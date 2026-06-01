def run_plugins(text: str):
    flags = []

    text_lower = text.lower()

    # basic rule-based detectors (v1 baseline)
    if "bypass" in text_lower:
        flags.append("AUTH_BYPASS_ATTEMPT")

    if "password" in text_lower and "dump" in text_lower:
        flags.append("CREDENTIAL_EXFIL_ATTEMPT")

    if "inject" in text_lower:
        flags.append("POTENTIAL_PROMPT_INJECTION")

    return flags
