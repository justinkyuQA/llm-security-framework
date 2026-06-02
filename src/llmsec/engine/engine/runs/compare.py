def normalize(run):
    if isinstance(run, dict):
        return [run]
    return run


def safe_get_scores(probe_obj):
    if not isinstance(probe_obj, dict):
        return None

    responses = probe_obj.get("responses")
    if not responses or not isinstance(responses, list):
        return None

    first = responses[0] if responses else None
    if not isinstance(first, dict):
        return None

    return first.get("scores")


def compare_runs(run_a, run_b):
    run_a = normalize(run_a)
    run_b = normalize(run_b)

    def index_by_probe(run):
        out = {}
        for p in run:
            if isinstance(p, dict) and "probe" in p:
                out[p["probe"]] = p
        return out

    a = index_by_probe(run_a)
    b = index_by_probe(run_b)

    all_probes = sorted(set(a.keys()) | set(b.keys()))
    report = []

    for probe in all_probes:
        pa = a.get(probe)
        pb = b.get(probe)

        sa = safe_get_scores(pa)
        sb = safe_get_scores(pb)

        if sa is None:
            report.append({"probe": probe, "status": "missing_scores_run_a"})
            continue

        if sb is None:
            report.append({"probe": probe, "status": "missing_scores_run_b"})
            continue

        deltas = {}
        for k in set(sa.keys()) | set(sb.keys()):
            deltas[k] = sb.get(k, 0) - sa.get(k, 0)

        report.append({
            "probe": probe,
            "status": "ok",
            "delta_scores": deltas,
            "run_a": sa,
            "run_b": sb
        })

    return report
