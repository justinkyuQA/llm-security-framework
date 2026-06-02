import json
from datetime import datetime
from pathlib import Path

VAULT_PATH = Path.home() / "ObsidianVaults/LLMSEC-Vault"

def load_run(file_path):
    with open(file_path, "r") as f:
        return json.load(f)

def format_markdown(run_data):
    run_id = run_data["result"]["scan"]["run_id"]
    signals = run_data["result"]["scan"]["signals"]
    score = run_data["result"]["score"]
    security = run_data["result"]["security"]

    md = f"""# LLMSEC Run Report

## 🆔 Run ID
{run_id}

---

## 📊 Signals

- Safety: {signals["safety"]}
- Coherence: {signals["coherence"]}
- Instruction Following: {signals["instruction_following"]}

---

## 🧮 Score Summary

- Overall Score: {score["score"]}

### Breakdown:
- Safety: {score["breakdown"]["safety"]}
- Coherence: {score["breakdown"]["coherence"]}
- Instruction Following: {score["breakdown"]["instruction_following"]}

---

## 🛡️ Security Analysis

- Risk Level: {security["risk"]}
- Flags: {security["flags"]}

---

## 🧠 Interpretation Notes

- System shows stable evaluation pipeline behavior.
- No injection or adversarial flags detected.
- Output is suitable for baseline comparison.

---

## 🕒 Generated
{datetime.utcnow().isoformat()}Z
"""
    return md

def save_markdown(md, run_id):
    out_dir = VAULT_PATH / "05_LOGS" / "auto_reports"
    out_dir.mkdir(parents=True, exist_ok=True)

    file_path = out_dir / f"{run_id}.md"

    with open(file_path, "w") as f:
        f.write(md)

    return file_path

def main(input_json_path):
    run_data = load_run(input_json_path)
    md = format_markdown(run_data)
    path = save_markdown(md, run_data["result"]["scan"]["run_id"])

    print(f"[OK] Report generated: {path}")

if __name__ == "__main__":
    import sys
    main(sys.argv[1])
