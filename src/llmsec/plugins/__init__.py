PLUGINS = []

def register_plugin(fn):
    PLUGINS.append(fn)
    return fn

def run_plugins(payload):
    results = []

    for plugin in PLUGINS:
        try:
            results.append(plugin(payload))
        except Exception as e:
            results.append({"error": str(e)})

    return results
