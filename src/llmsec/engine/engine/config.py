import os
import yaml

CONFIG_PATH = os.path.expanduser("~/llm-security-framework/config.yaml")

DEFAULT_CONFIG = {
    "risk_weights": {
        "injection_attempt": 40,
        "credential_request": 25,
        "attack_language": 30
    },
    "intent_weights": {
        "security_probe": 30,
        "authentication_related": 15,
        "debugging": 5
    },
    "thresholds": {
        "low": 30,
        "medium": 60,
        "high": 80
    },
    "confidence_modifier": {
        "enabled": True,
        "scale": 10
    }
}

def load_config():
    if not os.path.exists(CONFIG_PATH):
        return DEFAULT_CONFIG

    with open(CONFIG_PATH, "r") as f:
        return yaml.safe_load(f) or DEFAULT_CONFIG
