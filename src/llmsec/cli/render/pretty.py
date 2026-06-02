from datetime import datetime

def print_report(data):

    report = data.get("report", {})

    print("\n" + "=" * 72)
    print("🧠 LLM SECURITY FRAMEWORK — EVALUATION REPORT")
    print("=" * 72)

    print(f"\n📌 HEADER: {report.get('header')}")

    latest = report.get("latest_run", {})

    print("\n🔬 LATEST RUN")
    print("-" * 72)
    print(latest)

    drift = report.get("drift")

    print("\n📊 DRIFT ANALYSIS")
    print("-" * 72)
    print(drift if drift else "No drift baseline available")

    summary = report.get("summary", {})

    print("\n📦 SYSTEM SUMMARY")
    print("-" * 72)
    print(f"Total Runs: {summary.get('runs_total')}")
    print(f"Drift Enabled: {summary.get('has_drift_data')}")

    print("\n🕒 Generated:", datetime.utcnow().isoformat())
    print("=" * 72 + "\n")
