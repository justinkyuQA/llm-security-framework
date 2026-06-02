import sys

from llmsec.engine.cli import main as engine_main
from llmsec.cli.render.pretty import print_report


def main():
    result = engine_main()

    if (
        isinstance(result, dict)
        and result.get("status") == "ok"
        and "report" in result
    ):
        print_report(result)
    else:
        print(result)

    return 0


if __name__ == "__main__":
    sys.exit(main())
