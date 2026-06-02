import time
import uuid

def wrap_run(data, model="mock", tags=None):
    return {
        "id": str(uuid.uuid4()),
        "timestamp": time.time(),
        "model": model,
        "tags": tags or [],
        "results": data
    }
