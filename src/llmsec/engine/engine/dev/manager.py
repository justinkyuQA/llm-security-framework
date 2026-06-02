import os
import signal
import subprocess
import time

PID_FILE = "/data/data/com.termux/files/home/llm-security-framework/.llmsec_server.pid"
LOG_FILE = "server.log"


def start():
    stop()  # always clean first

    cmd = [
        "python",
        "src/engine/api/server.py"
    ]

    env = os.environ.copy()
    env["PYTHONPATH"] = "src"

    with open(LOG_FILE, "a") as log:
        process = subprocess.Popen(
            cmd,
            stdout=log,
            stderr=log,
            env=env
        )

    with open(PID_FILE, "w") as f:
        f.write(str(process.pid))

    print(f"[DEV] Server started PID={process.pid}")


def stop():
    if not os.path.exists(PID_FILE):
        print("[DEV] No PID file found")
        return

    with open(PID_FILE) as f:
        pid = int(f.read().strip())

    try:
        os.kill(pid, signal.SIGKILL)
        print(f"[DEV] Stopped PID={pid}")
    except ProcessLookupError:
        print("[DEV] Process already gone")

    os.remove(PID_FILE)


def status():
    if not os.path.exists(PID_FILE):
        print("[DEV] Not running")
        return

    with open(PID_FILE) as f:
        pid = f.read().strip()

    print(f"[DEV] Server PID: {pid}")


def restart():
    stop()
    time.sleep(1)
    start()
