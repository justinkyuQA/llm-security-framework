import os

DOCS_ROOT = "docs"

STRUCTURE = {
    "architecture": "docs/architecture",
    "specs": "docs/specs",
    "roadmap": "docs/roadmap",
    "logs": "docs/logs",
}


def init_docs():
    """Create full docs structure safely."""
    for _, path in STRUCTURE.items():
        os.makedirs(path, exist_ok=True)

    print("[DOCS] Initialized structure")


def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w") as f:
        f.write(content)

    print(f"[DOCS] Wrote {path}")


def export_architecture():
    write_file(
        "docs/architecture/architecture.md",
        "# Architecture\n\nLLMSEC modular system overview.\n"
    )


def export_roadmap():
    write_file(
        "docs/roadmap/roadmap.md",
        "# Roadmap\n\nPhases and system evolution tracking.\n"
    )


def export_specs():
    write_file(
        "docs/specs/evaluation_spec.md",
        "# Evaluation Spec\n\nScoring + drift + safety metrics.\n"
    )
