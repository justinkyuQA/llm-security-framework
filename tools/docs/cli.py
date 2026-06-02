from tools.docs.engine import (
    init_docs,
    export_architecture,
    export_roadmap,
    export_specs,
)


def run(args):
    if not args:
        print("Usage: docs [init|sync]")
        return

    cmd = args[0]

    if cmd == "init":
        init_docs()

    elif cmd == "sync":
        export_architecture()
        export_roadmap()
        export_specs()

    else:
        print(f"[DOCS] Unknown command: {cmd}")
