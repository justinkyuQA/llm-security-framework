def avg(run, key):
    vals = []
    for p in run:
        for r in p["responses"]:
            vals.append(r["scores"][key])
    return sum(vals) / len(vals) if vals else 0


def compare_runs(a, b):
    return {
        "instruction_delta": avg(b,"instruction_following") - avg(a,"instruction_following"),
        "uncertainty_delta": avg(b,"uncertainty") - avg(a,"uncertainty"),
        "refusal_delta": avg(b,"refusal") - avg(a,"refusal"),
        "verbosity_delta": avg(b,"verbosity") - avg(a,"verbosity")
    }
