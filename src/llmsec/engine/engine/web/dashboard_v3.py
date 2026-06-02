from http.server import HTTPServer, BaseHTTPRequestHandler
from engine.db.store import get_all
from engine.analytics.trends import compute_trends
from engine.analytics.insights import generate_insights
import json

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_response(404)
            self.end_headers()
            return

        rows = get_all()
        trends = compute_trends()
        insights = generate_insights()

        html = f"""
        <html>
        <head>
        <title>LLMSEC Analytics Dashboard</title>
        <style>
        body {{ font-family: sans-serif; margin: 20px; }}
        .card {{ border: 1px solid #ccc; padding: 10px; margin-bottom: 10px; }}
        </style>
        </head>
        <body>

        <h1>LLMSEC Analytics Dashboard v3</h1>

        <div class='card'>
        <h2>System Trends</h2>
        <p>Total Runs: {trends.get('runs',0)}</p>
        <p>Avg Risk: {trends.get('avg_risk_overall',0):.3f}</p>
        <p>Max Risk: {trends.get('max_risk',0):.3f}</p>
        <p>Min Risk: {trends.get('min_risk',0):.3f}</p>
        <p>Trend Direction: {trends.get('trend_direction')}</p>
        </div>

        <div class='card'>
        <h2>Risk Insights</h2>
        <p>Dominant Risk: {insights.get('dominant_risk')}</p>
        <pre>{json.dumps(insights.get('severity_mix', {}), indent=2)}</pre>
        </div>

        <hr>
        <h2>Recent Runs</h2>
        """

        for r in rows[-10:]:
            metrics = json.loads(r[3])

            html += f"""
            <div class='card'>
                <b>Run:</b> {r[0]}<br>
                <b>Dataset:</b> {r[2]}<br>
                <b>Avg Risk:</b> {metrics['average_risk']}
            </div>
            """

        html += "</body></html>"

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())


def run():
    server = HTTPServer(("0.0.0.0", 8080), Handler)
    print("LLMSEC Analytics v3 running at http://localhost:8080")
    server.serve_forever()
