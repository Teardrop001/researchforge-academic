from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()
if __name__ == "__main__":
    host, port = "127.0.0.1", int(os.environ.get("PORT", "8765"))
    print(f"ResearchForge running at http://{host}:{port} - Ctrl+C to stop")
    ThreadingHTTPServer((host, port), Handler).serve_forever()
