import http.server
import socketserver
import json
from engine.db.store import get_all

PORT = 8080

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            rows = get_all()

            html = "<h1>LLMSEC Dashboard</h1><hr>"

            for r in rows:
                run_id = r[0]
                timestamp = r[1]
                dataset = r[2]
                metrics = json.loads(r[3])

                html += f"""
                <div style='margin-bottom:20px;'>
                    <h3>Run {run_id}</h3>
                    <p><b>Time:</b> {timestamp}</p>
                    <p><b>Dataset:</b> {dataset}</p>
                    <p><b>Avg Risk:</b> {metrics['average_risk']}</p>
                </div>
                <hr>
                """

            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(html.encode())

        else:
            super().do_GET()


def run_server():
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"Dashboard running at http://localhost:{PORT}")
        httpd.serve_forever()


if __name__ == "__main__":
    run_server()
