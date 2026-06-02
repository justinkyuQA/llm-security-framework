from flask import Flask, jsonify
from engine.mri.scanner import run_mri_scan

app = Flask(__name__)

@app.route("/")
def index():
    return jsonify(run_mri_scan())

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

from engine.dashboard.charts import plot_scores
from engine.mri.scanner import run_mri_scan

@app.route("/chart")
def chart():
    run = run_mri_scan()
    plot_scores(run)
    return {"status": "chart rendered"}

from flask import jsonify
from engine.runs.store import list_runs, load_run
from engine.analysis.drift import compute_drift

@app.route("/runs")
def runs():
    return jsonify(list_runs())


@app.route("/compare/<a>/<b>")
def compare(a, b):
    ra = load_run(a)
    rb = load_run(b)
    return jsonify(compute_drift(ra, rb))
