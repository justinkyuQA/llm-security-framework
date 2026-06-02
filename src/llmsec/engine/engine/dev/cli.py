from engine.dev.manager import start, stop, restart, status
import sys

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"

    if cmd == "start":
        start()
    elif cmd == "stop":
        stop()
    elif cmd == "restart":
        restart()
    elif cmd == "status":
        status()
    else:
        print("Usage: llmsec dev [start|stop|restart|status]")


if __name__ == "__main__":
    main()
