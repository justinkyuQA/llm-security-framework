from collections import defaultdict

_LISTENERS = defaultdict(list)


def subscribe(event_type, fn):
    _LISTENERS[event_type].append(fn)


def emit(event_type, data):
    for fn in _LISTENERS[event_type]:
        try:
            fn(data)
        except Exception as e:
            print(f"[event error] {event_type}: {e}")
