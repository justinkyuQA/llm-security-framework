import json
from datetime import datetime

def generate_report(result: dict, mode: str = "text"):
    result = dict(result)
    result["timestamp"] = datetime.utcnow().isoformat()

    if mode == "json":
        return json.dumps(result, indent=2)

    return f"""
========================
LLM SECURITY REPORT
========================
Time: {result['timestamp']}

INPUT:
{result['input']}

INTENT:
{result['intent']}

RISK FLAGS:
{', '.join(result['risk_flags']) or 'none'}

CONFIDENCE:
{result['confidence']}

METADATA:
{result['metadata']}
========================
"""
