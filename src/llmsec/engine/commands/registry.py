COMMANDS = {}

def register(name):
    def wrapper(fn):
        COMMANDS[name] = fn
        return fn
    return wrapper

def dispatch(cmd, args):
    fn = COMMANDS.get(cmd)

    if not fn:
        return {
            "status": "error",
            "error": f"unknown command: {cmd}",
            "available": sorted(COMMANDS.keys())
        }

    try:
        return fn(args)
    except Exception as e:
        return {
            "status": "error",
            "error": str(e),
            "command": cmd
        }
