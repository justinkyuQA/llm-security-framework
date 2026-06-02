import threading
from llmsec.engine.commands.registry import dispatch

def run_async(cmd, args):
    def task():
        dispatch(cmd, args)

    t = threading.Thread(target=task)
    t.start()
    return {"status": "queued"}
