PLUGIN_STORE = {}

def register(name: str, version: str, fn):
    key = f"{name}@{version}"
    PLUGIN_STORE[key] = fn


def list_plugins():
    return list(PLUGIN_STORE.keys())


def run_plugin(name: str, text: str):
    fn = PLUGIN_STORE.get(name)
    if not fn:
        return []
    return fn(text)
