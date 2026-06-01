def to_markdown(results):
    out = "# LLM Security Report\n\n"
    for r in results:
        out += f"""
## Entry

- Input: {r['input']}
- Risk Score: {r.get('risk_score', 0)}
- Flags: {', '.join(r['risk_flags'])}

"""
    return out


def to_html(results):
    html = "<html><body><h1>LLM Security Report</h1>"

    for r in results:
        html += f"""
        <div style='margin-bottom:20px'>
            <h3>Entry</h3>
            <p><b>Input:</b> {r['input']}</p>
            <p><b>Risk Score:</b> {r.get('risk_score',0)}</p>
            <p><b>Flags:</b> {', '.join(r['risk_flags'])}</p>
        </div>
        """

    html += "</body></html>"
    return html
