import os
import signal
import subprocess
import time
import socket

from engine.runtime.logs import log

PID_FILE = ".llmsec.pid"
PORT = 8000


def is_port_open(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        return s.connect_ex(("127.0.0.1", port)) == 0
    finally:
        s.close()


def kill_port(port):
    try:
        output = os.popen(f"lsof -t -i:{port}").read().strip()
        if output:
            for pid in output.split("\n"):
                if pid:
                    os.kill(int(pid), signal.SIGKILL)
                    log(f"Killed PID {pid} on port {port}", "WARN")
    except Exception as e:
        log(f"Port kill error: {e}", "ERROR")


def start():
    if os.path.exists(PID_FILE):
        log("Daemon already running", "WARN")
        return

    if is_port_open(PORT):
        log("Port busy, cleaning...", "WARN")
        kill_port(PORT)
        time.sleep(1)

    log("Starting API daemon...")

    proc = subprocess.Popen(
        ["python", "src/engine/api/server.py"],
        env={**os.environ, "PYTHONPATH": "src"}
    )

    with open(PID_FILE, "w") as f:
        f.write(str(proc.pid))

    log(f"Daemon started PID={proc.pid}")


def stop():
    if not os.path.exists(PID_FILE):
        log("No daemon running", "WARN")
        return

    with open(PID_FILE) as f:
        pid = int(f.read().strip())

    try:
        os.kill(pid, signal.SIGKILL)
        log(f"Stopped PID={pid}")
    except Exception as e:
        log(f"Stop error: {e}", "ERROR")

    if os.path.exists(PID_FILE):
        os.remove(PID_FILE)

    kill_port(PORT)


def status():
    return {
        "running": os.path.exists(PID_FILE),
        "port_open": is_port_open(PORT)
    }
