import json
import os
from datetime import datetime

LOG_FILE = os.path.expanduser(
    "~/llm-security-framework/reports/audit.jsonl"
)

def log_result(result):
    record = dict(result)
    record["logged_at"] = datetime.utcnow().isoformat()

    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(record) + "\n")
