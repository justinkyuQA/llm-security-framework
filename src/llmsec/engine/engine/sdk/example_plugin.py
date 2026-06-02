from engine.sdk.registry import register_plugin

def detect(text: str):
    if "bypass" in text.lower():
        return ["SDK_AUTH_BYPASS"]
    return []

register_plugin("example", detect)
