import json
import os

STORE_PATH = os.path.expanduser(
    "~/llm-security-framework/reports/experiments.jsonl"
)

def save_experiment(exp: dict):
    os.makedirs(os.path.dirname(STORE_PATH), exist_ok=True)

    with open(STORE_PATH, "a") as f:
        f.write(json.dumps(exp) + "\n")
