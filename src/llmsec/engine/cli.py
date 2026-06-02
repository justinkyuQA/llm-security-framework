import sys
import json

from llmsec.engine.commands.registry import register, dispatch
from llmsec.engine.commands.core import register_all

# register commands FIRST (no decorators executed at import time anymore)
register_all(register)

def main(argv=None):
    argv = argv or sys.argv[1:]

    if not argv:
        print(json.dumps({"error": "no command provided"}))
        return 1

    cmd = argv[0]
    args = argv[1:]

    result = dispatch(cmd, args)

    print(json.dumps(result, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
