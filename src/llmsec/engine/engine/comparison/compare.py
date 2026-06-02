def compare_runs(run_a: dict, run_b: dict) -> dict:
    a = run_a["metrics"]
    b = run_b["metrics"]

    return {
        "risk_delta": b["average_risk"] - a["average_risk"],
        "severity_shift": {
            "low": b["severity_distribution"]["low"] - a["severity_distribution"]["low"],
            "medium": b["severity_distribution"]["medium"] - a["severity_distribution"]["medium"],
            "high": b["severity_distribution"]["high"] - a["severity_distribution"]["high"],
            "critical": b["severity_distribution"]["critical"] - a["severity_distribution"]["critical"]
        }
    }
