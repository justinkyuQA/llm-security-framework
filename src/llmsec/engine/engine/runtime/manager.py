import os
import signal
import subprocess
import time

PID_FILE = ".llmsec_server.pid"
PORT = 8000


def start_server():
    if os.path.exists(PID_FILE):
        print("Server already running (pid file exists). Use stop first.")
        return

    print("Starting API server...")

    proc = subprocess.Popen(
        ["python", "src/engine/api/server.py"],
        env={**os.environ, "PYTHONPATH": "src"}
    )

    with open(PID_FILE, "w") as f:
        f.write(str(proc.pid))

    print(f"Server started PID={proc.pid}")


def stop_server():
    if not os.path.exists(PID_FILE):
        print("No pid file found.")
        return

    with open(PID_FILE) as f:
        pid = int(f.read().strip())

    try:
        os.kill(pid, signal.SIGKILL)
        print(f"Killed process {pid}")
    except ProcessLookupError:
        print("Process already stopped.")

    os.remove(PID_FILE)


def restart_server():
    stop_server()
    time.sleep(1)
    start_server()


def status():
    if not os.path.exists(PID_FILE):
        return {"running": False}

    with open(PID_FILE) as f:
        pid = int(f.read().strip())

    return {"running": True, "pid": pid}
