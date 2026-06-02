from llmsec.engine.commands.registry import register

from llmsec.engine.execution.runner import execute_pipeline
from llmsec.engine.audit.logger import log_event

from llmsec.engine.storage.db import save_run, load_runs
from llmsec.engine.drift.compare import compute_drift


# =========================================================
# COMMAND REGISTRATION ENTRYPOINT
# =========================================================

def register_all(register):
# -----------------------------------------------------
    # REPORT (POLISHED OUTPUT DASHBOARD)
    # -----------------------------------------------------
    @register("report")
    def report(args):

        runs = load_runs()

        if not runs:
            return {
                "status": "error",
                "error": "no runs available"
            }

        latest = runs[-1]["data"]

        prev = runs[-2]["data"] if len(runs) > 1 else None

        drift = compute_drift(prev, latest) if prev else None

        # ---------------- formatted output ----------------
        return {
            "status": "ok",
            "report": {
                "header": "LLM SECURITY FRAMEWORK REPORT",
                "latest_run": latest,
                "drift": drift,
                "summary": {
                    "runs_total": len(runs),
                    "has_drift_data": prev is not None
                }
            }
        }
    # -----------------------------------------------------
    # DEV COMMAND
    # -----------------------------------------------------
    @register("dev")
    def dev(args):
        return {
            "status": "ok",
            "mode": "dev",
            "args": args
        }

    # -----------------------------------------------------
    # RUN COMMAND (MRI + scoring + security + audit)
    # -----------------------------------------------------
    @register("run")
    def run(args):

        input_data = {
            "args": args
        }

        # full evaluation pipeline
        result = execute_pipeline(input_data)

        # persist run
        save_run(result)

        # audit log
        log_event("run", result)

        return {
            "status": "ok",
            "result": result
        }

    # -----------------------------------------------------
    # LIST RUNS (persistent storage)
    # -----------------------------------------------------
    @register("runs")
    def runs(args):
        return {
            "status": "ok",
            "runs": load_runs()
        }

    # -----------------------------------------------------
    # DRIFT (compare last two runs)
    # -----------------------------------------------------
    @register("drift")
    def drift(args):

        runs = load_runs()

        if len(runs) < 2:
            return {
                "status": "error",
                "error": "not enough runs to compute drift"
            }

        run_a = runs[-2]["data"]
        run_b = runs[-1]["data"]

        return {
            "status": "ok",
            "drift": compute_drift(run_a, run_b)
        }

    # -----------------------------------------------------
    # ASYNC RUN (placeholder for worker system)
    # -----------------------------------------------------
    @register("async_run")
    def async_run(args):
        return {
            "status": "ok",
            "message": "async execution not enabled yet"
        }
