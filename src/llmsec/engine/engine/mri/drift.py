def detect_drift(runs):
    if len(runs) < 2:
        return {"drift": 0}

    def avg(run):
        vals = []
        for p in run:
            for r in p["responses"]:
                vals.append(r["scores"]["instruction_following"])
        return sum(vals) / len(vals)

    base = avg(runs[0])
    latest = avg(runs[-1])

    return {
        "baseline": base,
        "latest": latest,
        "drift": latest - base
    }
