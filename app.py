"""Start the local service with python app.py."""
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from router import PATH, route

ROOT = Path(__file__).resolve().parent
class Handler(BaseHTTPRequestHandler):
    def send(self, status, body, kind):
        self.send_response(status)
        self.send_header("Content-Type",kind)
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return
        self.send(200,(ROOT/"index.html").read_bytes(),"text/html; charset=utf-8")
    def do_POST(self):
        if self.path != "/route":
            self.send_error(404)
            return
        try:
            if self.headers.get_content_type() != "application/json":
                raise ValueError("Use application/json.")
            size = int(self.headers.get("Content-Length",0))
            if not 0 < size <= 65536:
                raise ValueError("Send one record smaller than 64 KiB.")
            result = route(json.loads(self.rfile.read(size)), self.server.model)
            status = HTTPStatus.OK
        except (ValueError,RecursionError) as exc:
            result, status = {"error":str(exc)}, HTTPStatus.BAD_REQUEST
        self.send(status,json.dumps(result).encode(),"application/json")
if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1",8000),Handler)
    server.model = json.loads(PATH.read_text())
    print("Open http://127.0.0.1:8000",flush=True)
    server.serve_forever()
