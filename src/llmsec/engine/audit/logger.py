import json
from datetime import datetime

LOG_FILE = "audit_log.jsonl"

def log_event(event_type, data):
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "type": event_type,
        "data": data
    }

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")

    return entry
