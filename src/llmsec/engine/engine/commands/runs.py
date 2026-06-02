from engine.commands.registry import register
from engine.runs.index import list_runs


@register("runs", "List all evaluation runs")
def runs(args):
    return list_runs()
