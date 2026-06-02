import json

def export_json(experiment: dict, path: str):
    with open(path, "w") as f:
        json.dump(experiment, f, indent=2)


def export_markdown(experiment: dict, path: str):
    m = experiment["metrics"]

    content = f"""
# LLMSEC Research Report

Run ID: {experiment['run_id']}
Dataset: {experiment['dataset']}

## Metrics
- Average Risk: {m['average_risk']}
- Low: {m['severity_distribution']['low']}
- Medium: {m['severity_distribution']['medium']}
- High: {m['severity_distribution']['high']}
- Critical: {m['severity_distribution']['critical']}
"""

    with open(path, "w") as f:
        f.write(content)
