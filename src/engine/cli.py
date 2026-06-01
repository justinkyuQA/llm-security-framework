import sys

from engine.interpretation.analyze import analyze
from engine.interpretation.report import generate_report


def scan_file(path):
    results = []

    with open(path, "r") as f:
        for line in f:
            line = line.strip()

            if line:
                results.append(analyze(line))

    return results


def main():
    if len(sys.argv) < 3:
        print("Usage:")
        print('  llmsec analyze "text"')
        print("  llmsec scan file.txt")
        return

    cmd = sys.argv[1]

    if cmd == "analyze":
        result = analyze(sys.argv[2])

        print("\n=== LLMSEC RESULT ===")
        print("Input:", result["input"])
        print("Intent:", result["intent"])
        print("Risk Score:", result["risk_score"])
        print("Severity:", result["severity"])
        print("Flags:", result["risk_flags"])

    elif cmd == "scan":
        results = scan_file(sys.argv[2])

        print(f"Scanned {len(results)} entries\n")

        for r in results:
            print(generate_report(r, "text"))

    else:
        print("Unknown command")


if __name__ == "__main__":
    main()
