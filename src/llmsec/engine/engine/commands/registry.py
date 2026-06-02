COMMANDS = {}
META = {}


def register(name, description=""):
    def wrapper(fn):
        COMMANDS[name] = fn
        META[name] = description
        return fn
    return wrapper


def run(command, args, json_mode=False):
    if command == "help":
        return META

    if command not in COMMANDS:
        return {
            "error": f"Unknown command: {command}",
            "available": list(COMMANDS.keys())
        }

    try:
        result = COMMANDS[command](args)
        return result
    except Exception as e:
        return {"error": str(e), "command": command}
