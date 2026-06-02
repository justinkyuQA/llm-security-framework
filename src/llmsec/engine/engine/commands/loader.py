import pkgutil
import importlib
import engine.commands


def load_commands():
    """
    Automatically imports all modules in engine.commands
    so they self-register via @register decorator.
    """
    for _, name, _ in pkgutil.iter_modules(engine.commands.__path__):
        importlib.import_module(f"engine.commands.{name}")
