def compute_drift(run_a, run_b):
    # minimal but structured baseline
    return {
        "difference": {
            "a_len": len(str(run_a)),
            "b_len": len(str(run_b))
        },
        "status": "ok"
    }
