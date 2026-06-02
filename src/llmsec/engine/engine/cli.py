import sys
import json
from engine.commands.loader import load_commands
from engine.commands.registry import run


def main():
    load_commands()

    if len(sys.argv) < 2:
        print("Usage: llmsec <command> [args...] [--json]")
        return

    args = sys.argv[1:]

    json_mode = False
    if "--json" in args:
        json_mode = True
        args.remove("--json")

    command = args[0]
    cmd_args = args[1:]

    result = run(command, cmd_args, json_mode=json_mode)

    if json_mode:
        print(json.dumps(result, indent=2))
    else:
        print(result)


if __name__ == "__main__":
    main()
