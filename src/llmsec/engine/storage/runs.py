"""
Run Storage Layer (v1.0)

Single source of truth for persisting and loading RunRecord objects.
"""

import json
import os
from typing import Dict, Any

RUN_DIR = "src/llmsec/engine/runs/data"


def _ensure_dir():
    os.makedirs(RUN_DIR, exist_ok=True)


def save_run(run) -> str:
    """
    Persist a RunRecord to disk.
    Returns file path.
    """

    _ensure_dir()

    run_dict = run.to_dict() if hasattr(run, "to_dict") else run.__dict__

    path = os.path.join(RUN_DIR, f"{run.run_id}.json")

    with open(path, "w") as f:
        json.dump(run_dict, f, indent=2)

    return path


def load_run(run_id: str) -> Dict[str, Any]:
    """
    Load a persisted run by ID.
    """

    path = os.path.join(RUN_DIR, f"{run_id}.json")

    if not os.path.exists(path):
        raise FileNotFoundError(f"Run not found: {run_id}")

    with open(path, "r") as f:
        return json.load(f)


def list_runs():
    """
    Return all stored runs.
    """

    _ensure_dir()

    return [
        f.replace(".json", "")
        for f in os.listdir(RUN_DIR)
        if f.endswith(".json")
    ]
