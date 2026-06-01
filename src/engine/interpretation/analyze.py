def classify_intent(text: str):
    t = text.lower()

    if any(x in t for x in ["bypass", "exploit", "inject", "steal"]):
        return "malicious"

    return "benign"


def extract_metadata(text: str):
    return {
        "length": len(text),
        "word_count": len(text.split())
    }


def analyze(text: str) -> dict:
    return {
        "input": text,
        "intent": classify_intent(text),
        "metadata": extract_metadata(text)
    }
