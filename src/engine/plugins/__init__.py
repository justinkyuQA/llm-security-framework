import os
import importlib

def load_plugins():
    plugins = []

    base_dir = os.path.dirname(__file__)

    for file in os.listdir(base_dir):
        if file.endswith(".py") and file not in ["__init__.py"]:
            module_name = file[:-3]
            mod = importlib.import_module(f"engine.plugins.{module_name}")
            plugins.append(mod)

    return plugins


def run_plugins(text, result):
    for plugin in load_plugins():
        if hasattr(plugin, "analyze"):
            result = plugin.analyze(text, result)
    return result
