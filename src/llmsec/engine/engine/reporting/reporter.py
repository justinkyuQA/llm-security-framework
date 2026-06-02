import json

def to_markdown(results):
    out = ["# LLMSEC Report\n"]

    for r in results:
        out.append(f"## Input: {r['input']}")
        out.append(f"- Intent: {r['intent']}")
        out.append(f"- Risk Score: {r['risk_score']}")
        out.append(f"- Severity: {r['severity']}")
        out.append(f"- Flags: {', '.join(r['flags'])}\n")

    return "\n".join(out)


def to_json(results):
    return json.dumps(results, indent=2)
