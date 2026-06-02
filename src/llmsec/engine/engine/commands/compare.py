from engine.commands.registry import register
from engine.runs.compare import compare_runs

@register("compare", "Compare two runs")
def compare(args):
    return compare_runs(args[0], args[1])
