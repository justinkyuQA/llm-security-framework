from engine.commands.registry import register
from engine.runs.index import get_run
from engine.analysis.drift import compute_drift


@register("drift", "Compare two runs")
def drift(args):
    if len(args) < 2:
        return {"error": "usage: drift <a> <b>"}

    a = get_run(args[0])
    b = get_run(args[1])

    if not a or not b:
        return {"error": "run not found"}

    return compute_drift(a["run"], b["run"])
