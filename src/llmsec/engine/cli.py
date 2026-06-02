import sys
import json

# Import engine CLI safely (avoid circular import crashes)
try:
    from llmsec.engine.cli import main as cli_main
except Exception as e:
    cli_main = None
    _import_error = e


def safe_json_output(data):
    """
    Guarantees stdout is valid JSON ONLY.
    No logs, no ints, no debug leaks.
    """
    sys.stdout.write(json.dumps(data))
    sys.stdout.flush()


def main():
    """
    Entry point for llmsec CLI.
    Acts as a thin, stable wrapper over engine CLI.
    """

    # If engine failed to import, return structured error
    if cli_main is None:
        safe_json_output({
            "status": "error",
            "error": "engine_cli_import_failed",
            "detail": str(_import_error),
        })
        sys.exit(1)

    try:
        # Pass CLI args (excluding script name)
        args = sys.argv[1:]

        # Call engine
        result = cli_main(args)

        # IMPORTANT: enforce JSON-only output contract
        if isinstance(result, dict):
            safe_json_output(result)
        else:
            safe_json_output({
                "status": "ok",
                "result": result
            })

        sys.exit(0)

    except Exception as e:
        # Never crash with raw traceback in stdout
        safe_json_output({
            "status": "error",
            "error": "runtime_exception",
            "message": str(e),
        })
        sys.exit(1)


if __name__ == "__main__":
    main()
