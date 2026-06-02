import time
from collections import deque

_LOGS = deque(maxlen=500)


def log(msg, level="INFO"):
    entry = {
        "time": time.time(),
        "level": level,
        "msg": msg
    }
    _LOGS.append(entry)


def get_logs():
    return list(_LOGS)
