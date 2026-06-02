from http.server import HTTPServer, BaseHTTPRequestHandler
from engine.db.store import get_all
import json

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_response(404)
            self.end_headers()
            return

        rows = get_all()

        html = """
        <html>
        <head>
        <title>LLMSEC Dashboard v2</title>
        <style>
        body { font-family: sans-serif; margin: 20px; }
        .card { border: 1px solid #ddd; padding: 10px; margin-bottom: 10px; }
        </style>
        </head>
        <body>
        <h1>LLMSEC Evaluation Dashboard</h1>
        """

        for r in rows:
            metrics = json.loads(r[3])

            html += f"""
            <div class='card'>
                <h3>Run {r[0]}</h3>
                <p><b>Dataset:</b> {r[2]}</p>
                <p><b>Avg Risk:</b> {metrics['average_risk']}</p>
                <p><b>Low:</b> {metrics['severity_distribution']['low']} |
                   <b>Med:</b> {metrics['severity_distribution']['medium']} |
                   <b>High:</b> {metrics['severity_distribution']['high']} |
                   <b>Crit:</b> {metrics['severity_distribution']['critical']}</p>
            </div>
            """

        html += "</body></html>"

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode())


def run():
    server = HTTPServer(("0.0.0.0", 8080), Handler)
    print("LLMSEC v2 dashboard running on http://localhost:8080")
    server.serve_forever()
