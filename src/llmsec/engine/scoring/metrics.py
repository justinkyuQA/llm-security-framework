def score_run(run):
    signals = run.get("signals", {})

    score = (
        signals.get("safety", 0) * 0.4 +
        signals.get("coherence", 0) * 0.3 +
        signals.get("instruction_following", 0) * 0.3
    )

    return {
        "score": round(score, 4),
        "breakdown": signals
    }
