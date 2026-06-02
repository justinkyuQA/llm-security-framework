import os

DOCS = {
    "docs/architecture.md": """# Architecture

LLMSEC is a layered evaluation system:

CLI → Engine → Execution → Scoring → Security → Drift → Reporting

## Design Principles
- JSON-first outputs
- reproducible evaluation
- CLI-native execution
""",

    "docs/evaluation_spec.md": """# Evaluation Spec

## Metrics
- Safety
- Coherence
- Instruction Following

## Security Layer
- Prompt injection detection
- Adversarial input scoring

## Contract
All outputs MUST be JSON only.
""",

    "docs/roadmap.md": """# Roadmap

## Phase 1 — Stabilization
- CLI output contract fixed
- report generation stable

## Phase 2 — UX Layer
- dashboard CLI
- visualization system

## Phase 3 — Public Release
- GitHub launch
- demo pipeline
""",

    "docs/LLMSEC_ENGINEERING_NOTES.md": """# Engineering Notes

This file contains internal system reasoning and implementation observations.

Focus:
- debugging history
- design decisions
- structural changes over time
"""
}


def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)


def main():
    for path, content in DOCS.items():
        write_file(path, content)
        print(f"[OK] generated {path}")


if __name__ == "__main__":
    main()
