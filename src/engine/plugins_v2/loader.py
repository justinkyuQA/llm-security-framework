import os
import importlib

PLUGIN_DIR = os.path.dirname(__file__)

def load_plugins():
    plugins = []

    for file in os.listdir(PLUGIN_DIR):
        if file.endswith(".py") and file != "__init__.py":
            module_name = f"engine.plugins_v2.{file[:-3]}"
            mod = importlib.import_module(module_name)

            if hasattr(mod, "run"):
                plugins.append(mod.run)

    return plugins


def run_plugins(text: str):
    flags = []

    for plugin in load_plugins():
        flags.extend(plugin(text) or [])

    return flags
