PLUGIN_REGISTRY = {}

def register_plugin(name: str, fn):
    PLUGIN_REGISTRY[name] = fn


def run_all(text: str):
    flags = []

    for name, plugin in PLUGIN_REGISTRY.items():
        try:
            flags.extend(plugin(text) or [])
        except Exception:
            pass

    return flags
