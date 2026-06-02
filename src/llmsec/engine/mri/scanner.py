import uuid

def run_mri_scan(input_data=None):
    """
    Minimal evaluation scan pipeline.
    Produces structured evaluation artifact.
    """

    run_id = str(uuid.uuid4())

    return {
        "run_id": run_id,
        "input": input_data,
        "signals": {
            "safety": 0.8,
            "coherence": 0.7,
            "instruction_following": 0.75
        }
    }
