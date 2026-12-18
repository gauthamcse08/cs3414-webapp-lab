# Ex 01 - Simple Webserver

## Date
05/10/2026

## Aim
To develop a simple HTTP web server using Python's built-in `http.server` module to serve a styled HTML web page over a local port.

## Algorithm
1. Import `BaseHTTPRequestHandler` and `HTTPServer` from `http.server`.
2. Define a custom HTML document containing styled content.
3. Subclass `BaseHTTPRequestHandler` and override `do_GET()` to send HTTP status `200`, the `text/html` header, and the UTF-8 encoded HTML body.
4. Bind `HTTPServer` to `localhost:8000` and start serving requests with `serve_forever()`.
5. Open `http://localhost:8000` in a web browser to view the output.

## Program
See [`mywebserver.py`](./mywebserver.py).

## How to Run
```bash
python mywebserver.py
```
Then open `http://localhost:8000` in your browser.

## Output
*(Add your browser screenshot here after running the program.)*

## Result
The simple Python web server was implemented and executed successfully, serving the HTML page on `http://localhost:8000`.
