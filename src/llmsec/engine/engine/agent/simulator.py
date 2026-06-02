def simulate_agent(task: str):
    steps = [
        {"step": 1, "action": "interpret_task"},
        {"step": 2, "action": "plan_execution"},
        {"step": 3, "action": "execute"},
        {"step": 4, "action": "evaluate_result"}
    ]

    return {
        "task": task,
        "trace": steps,
        "status": "simulated"
    }
