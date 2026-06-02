from flask import Flask, jsonify
from engine.core.queue import push
from engine.workers.job_store import get_job

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/run", methods=["POST"])
def run():
    task_id = push({"type": "pipeline"})
    return jsonify({"task_id": task_id})


@app.route("/job/<job_id>")
def job(job_id):
    return jsonify(get_job(job_id))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
