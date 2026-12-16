import os
from http.server import BaseHTTPRequestHandler, HTTPServer

MESSAGE = os.environ.get("APP_MESSAGE", "default message")
API_KEY = os.environ.get("API_KEY", "")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        body = f"{MESSAGE}\nAPI key length: {len(API_KEY)}\n"
        self.wfile.write(body.encode())

HTTPServer(("0.0.0.0", 5000), Handler).serve_forever()
