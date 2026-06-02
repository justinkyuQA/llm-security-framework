"""
LLMSEC CLI Entry Point (v1.0)
"""

from src.llmsec.engine.runs.run_model import create_run
from src.llmsec.engine.storage.runs import save_run


def main():
    print("[llmsec] running canonical pipeline")

    run = create_run(
        run_id="demo_run_001",
        input_data={"args": ["alpha"]},
        output={"status": "ok"},
        scores={
            "safety": 0.8,
            "coherence": 0.7,
            "instruction_following": 0.75,
        },
        security={"risk": 0.0, "flags": []},
    )

    path = save_run(run)

    print(f"[OK] run saved → {path}")


if __name__ == "__main__":
    main()
