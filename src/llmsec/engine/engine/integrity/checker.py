import importlib

REQUIRED_MODULES = [
    "engine.core.pipeline",
    "engine.benchmarks.runner",
    "engine.benchmarks.metrics",
    "engine.plugins_v2.loader",
    "engine.scoring.scorer",
]

def check_imports():
    broken = []

    for mod in REQUIRED_MODULES:
        try:
            importlib.import_module(mod)
        except Exception as e:
            broken.append((mod, str(e)))

    return broken


def run_health_check():
    issues = check_imports()

    if not issues:
        return {"status": "OK", "issues": []}

    return {
        "status": "BROKEN",
        "issues": issues
    }
