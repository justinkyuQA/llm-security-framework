from engine.commands.registry import register
from engine.runtime.logs import get_logs


@register("logs", "Show system logs")
def logs(args):
    return get_logs()
