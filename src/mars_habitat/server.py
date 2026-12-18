"""Local-only HTTP server for ARA 1430 (127.0.0.1:14300)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import design, demo
from .web import PAGE

PORT = 14300

def _public(r):
    return {"metrics": r["metrics"], "verdict": r["verdict"], "rows": r["rows"]}

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": "ara1430", "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, json.dumps(_public(demo())))
        else:
            self._send(404, json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/design":
            return self._send(404, json.dumps({"error": "not found"}))
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            self._send(200, json.dumps(_public(design(body))))
        except Exception as e:
            self._send(400, json.dumps({"error": str(e)}))
    def log_message(self, *args):
        pass

def serve():
    print(f"ARA 1430 at http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
