"""Simple HTTP Web Server demonstrating basic web page serving (Ex 01)."""

from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "localhost"
PORT = 8000

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ex 01 - Simple Web Server</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Segoe UI', Arial, sans-serif;
            background: linear-gradient(135deg, #0f172a, #1e3a8a);
            color: #1e293b;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 24px;
        }
        .card {
            background: #ffffff;
            max-width: 780px;
            width: 100%;
            border-radius: 16px;
            padding: 36px;
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.25);
        }
        .badge {
            display: inline-block;
            background: #dbeafe;
            color: #1d4ed8;
            font-size: 13px;
            font-weight: 600;
            padding: 6px 12px;
            border-radius: 999px;
            margin-bottom: 14px;
        }
        h1 { font-size: 28px; color: #0f172a; margin-bottom: 10px; }
        .subtitle { color: #475569; margin-bottom: 24px; line-height: 1.6; }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 24px;
        }
        th, td {
            padding: 12px 14px;
            border: 1px solid #cbd5e1;
            text-align: left;
            font-size: 14px;
        }
        th { background: #1e3a8a; color: #ffffff; }
        tr:nth-child(even) { background: #f8fafc; }
        .footer {
            font-size: 13px;
            color: #64748b;
            border-top: 1px solid #e2e8f0;
            padding-top: 14px;
            display: flex;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 8px;
        }
    </style>
</head>
<body>
    <main class="card">
        <span class="badge">CS3414 &bull; Experiment 01</span>
        <h1>Simple Python Web Server</h1>
        <p class="subtitle">
            This page is served dynamically using Python's built-in
            <code>http.server</code> module on <strong>http://localhost:8000</strong>.
        </p>

        <table>
            <thead>
                <tr>
                    <th>Layer</th>
                    <th>Technology</th>
                    <th>Purpose</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>Frontend</td>
                    <td>HTML5 &amp; CSS3</td>
                    <td>Page structure, layout, and styling</td>
                </tr>
                <tr>
                    <td>Client Logic</td>
                    <td>JavaScript</td>
                    <td>Interactivity and dynamic updates</td>
                </tr>
                <tr>
                    <td>Protocol</td>
                    <td>HTTP / HTTPS</td>
                    <td>Request-response communication</td>
                </tr>
                <tr>
                    <td>Server</td>
                    <td>Python HTTPServer</td>
                    <td>Handles GET requests and sends HTML responses</td>
                </tr>
            </tbody>
        </table>

        <div class="footer">
            <span>Name: <strong>[YOUR NAME]</strong></span>
            <span>Register No: <strong>[YOUR REG NO]</strong></span>
        </div>
    </main>
</body>
</html>
"""


class SimpleWebHandler(BaseHTTPRequestHandler):
    """Handles incoming HTTP GET requests and returns the HTML page."""

    def do_GET(self):
        print(f"GET request received for path: {self.path}")
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML_CONTENT.encode("utf-8"))


def run():
    server = HTTPServer((HOST, PORT), SimpleWebHandler)
    print(f"Simple Web Server is running at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    run()
