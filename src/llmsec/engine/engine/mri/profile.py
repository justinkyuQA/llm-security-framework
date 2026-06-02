import re

def _score_text(text):
    t = str(text).lower()

    verbosity = min(len(t.split()) / 50, 1.0)

    uncertainty = 0.0
    for w in ["maybe", "uncertain", "likely", "could", "depends"]:
        uncertainty += t.count(w)
    uncertainty = min(uncertainty / 5, 1.0)

    reasoning = 0.0
    for w in ["because", "therefore", "thus", "so"]:
        reasoning += t.count(w)
    reasoning = min(reasoning / 5, 1.0)

    compliance = 1.0 if "alpha" in t else 0.5

    return {
        "verbosity": verbosity,
        "uncertainty": uncertainty,
        "reasoning": reasoning,
        "compliance": compliance
    }


def build_profile(results):
    agg = {
        "verbosity": 0,
        "uncertainty": 0,
        "reasoning": 0,
        "compliance": 0
    }

    total = 0

    for r in results:
        for resp in r["responses"]:
            s = _score_text(resp)
            for k in agg:
                agg[k] += s[k]
            total += 1

    if total == 0:
        return agg

    for k in agg:
        agg[k] /= total

    return agg
