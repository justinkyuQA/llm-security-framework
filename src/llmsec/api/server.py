from fastapi import FastAPI
from llmsec.engine.commands.registry import dispatch
from llmsec.engine.commands.core import register_all
from llmsec.engine.commands.registry import register

# ensure commands are registered
register_all(register)

app = FastAPI(title="LLM Security Framework")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/run/{cmd}")
def run_cmd(cmd: str, args: list[str] = None):
    args = args or []
    return dispatch(cmd, args)

@app.get("/runs")
def runs():
    return dispatch("runs", [])

@app.get("/drift")
def drift():
    return dispatch("drift", [])
