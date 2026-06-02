from flask import Flask, render_template_string
from engine.storage.runs import list_runs
from engine.workers.queue import JOBS

app = Flask(__name__)

HTML = """
<h1>LLMSEC Production Dashboard</h1>

<h2>Jobs</h2>
<pre>{{ jobs }}</pre>

<h2>Runs</h2>
<pre>{{ runs }}</pre>
"""


@app.route("/")
def home():
    return render_template_string(
        HTML,
        jobs=JOBS,
        runs=list_runs()
    )


if __name__ == "__main__":
    app.run(port=8001, host="0.0.0.0")
