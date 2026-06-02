from engine.integrity.checker import run_health_check


def doctor():
    report = run_health_check()

    print("\n=== LLMSEC SYSTEM HEALTH CHECK ===")

    print("Status:", report["status"])

    if report["issues"]:
        print("\nIssues detected:\n")
        for mod, err in report["issues"]:
            print(f"- {mod}")
            print(f"  ERROR: {err}\n")
    else:
        print("No issues detected. System stable.")
