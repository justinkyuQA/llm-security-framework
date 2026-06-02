limport os
from datetime import datetime

OUTPUT_DIR = "ObsidianVault/LLMSEC"


def ensure_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def normalize_run(run):
    if hasattr(run, "to_dict"):
        return run.to_dict()
    return run


def format_markdown(run: dict) -> str:
    return f"""# Run Report: {run.get('run_id')}

## Timestamp
{run.get('timestamp')}

---

## Input
```json
{run.get('input')}
