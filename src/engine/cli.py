import sys

from engine.harness.run import run_experiment
from engine.benchmarks.runner import run_benchmark
from engine.benchmarks.metrics import summarize
from engine.cli_doctor import doctor
from engine.spec.generate_docs import generate_spec_report


def main():
    if len(sys.argv) < 2:
        print("Commands:")
        print(" eval <dataset>")
        print(" benchmark <dataset>")
        print(" doctor")
        print(" spec")
        return

    cmd = sys.argv[1]

    if cmd == "eval":
        print(run_experiment(sys.argv[2]))

    elif cmd == "benchmark":
        print(summarize(run_benchmark(sys.argv[2])))

    elif cmd == "doctor":
        doctor()

    elif cmd == "spec":
        print(generate_spec_report())

    else:
        print("Unknown command")


if __name__ == "__main__":
    main()
