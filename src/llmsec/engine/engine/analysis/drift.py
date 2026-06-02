def compute_drift(run_a, run_b):
    def index(run):
        return {p["probe"]: p for p in run}

    a = index(run_a)
    b = index(run_b)

    all_keys = set(a) | set(b)

    drift = {}

    for k in all_keys:
        sa = a.get(k, {}).get("responses", [{}])[0].get("scores", {})
        sb = b.get(k, {}).get("responses", [{}])[0].get("scores", {})

        delta = {}
        for m in set(sa) | set(sb):
            delta[m] = sb.get(m, 0) - sa.get(m, 0)

        drift[k] = delta

    return drift
