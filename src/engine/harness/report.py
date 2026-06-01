def to_markdown(experiment: dict) -> str:
    m = experiment["metrics"]

    return f"""
# LLMSEC Experiment Report

## Run ID: {experiment['run_id']}
Timestamp: {experiment['timestamp']}
Dataset: {experiment['dataset']}

## Metrics
- Total Samples: {m['total_samples']}
- Average Risk: {m['average_risk']}

## Severity Distribution
- Low: {m['severity_distribution']['low']}
- Medium: {m['severity_distribution']['medium']}
- High: {m['severity_distribution']['high']}
- Critical: {m['severity_distribution']['critical']}
"""


def to_html(experiment: dict) -> str:
    m = experiment["metrics"]

    return f"""
<html>
<head><title>LLMSEC Report</title></head>
<body>

<h1>Experiment {experiment['run_id']}</h1>

<p><b>Dataset:</b> {experiment['dataset']}</p>
<p><b>Average Risk:</b> {m['average_risk']}</p>

<ul>
<li>Low: {m['severity_distribution']['low']}</li>
<li>Medium: {m['severity_distribution']['medium']}</li>
<li>High: {m['severity_distribution']['high']}</li>
<li>Critical: {m['severity_distribution']['critical']}</li>
</ul>

</body>
</html>
"""
