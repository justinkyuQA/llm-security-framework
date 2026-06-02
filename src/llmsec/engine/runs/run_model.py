"""
Canonical Run Model (v1.0)

This module defines the single source-of-truth data structure
for all evaluation runs in the LLMSEC system.
"""

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Any, Dict


@dataclass
class RunRecord:
    """
    Immutable representation of a single evaluation run.
    """

    run_id: str
    timestamp: str
    input: Dict[str, Any]
    output: Dict[str, Any]
    scores: Dict[str, Any]
    security: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert run record into JSON-serializable dictionary.
        """
        return asdict(self)


def create_run(
    run_id: str,
    input_data: Dict[str, Any],
    output: Dict[str, Any],
    scores: Dict[str, Any],
    security: Dict[str, Any],
) -> RunRecord:
    """
    Factory function for creating standardized run objects.
    Ensures all runs are timestamped and structurally consistent.
    """

    return RunRecord(
        run_id=run_id,
        timestamp=datetime.utcnow().isoformat(),
        input=input_data,
        output=output,
        scores=scores,
        security=security,
    )
