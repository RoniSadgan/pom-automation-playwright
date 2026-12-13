"""Serve the PayFlow practice wallet app (sites/fintech/app/) on localhost.

    .venv/bin/python -m sites.fintech.server [--port 8766]

Clean paths map to pages: / and /login -> login.html, /dashboard -> dashboard.html,
/activity -> activity.html, /wallet -> wallet.html. GET /health returns a JSON status.
The site's conftest starts it automatically for pytest (on a free port); start it by hand for pom-scan.
"""

from __future__ import annotations

import argparse
import json
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

APP_DIR = Path(__file__).parent / "app"
DEFAULT_PORT = 8766
ROUTES = {"/": "/login.html", "/login": "/login.html", "/dashboard": "/dashboard.html",
          "/activity": "/activity.html", "/wallet": "/wallet.html"}
HEALTH_PATH = "/health"  # JSON status for health checks and the API tests (tests/api/)


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self) -> None:
        if not self._serve_health(include_body=True):
            self._route()
            super().do_GET()

    def do_HEAD(self) -> None:  # same routing as GET, so HEAD /dashboard is 200 like GET /dashboard
        if not self._serve_health(include_body=False):
            self._route()
            super().do_HEAD()

    def _route(self) -> None:
        """Map a clean path to its page file, keeping the query string."""
        path, _, query = self.path.partition("?")
        self.path = ROUTES.get(path.rstrip("/") or "/", path) + (f"?{query}" if query else "")

    def _serve_health(self, include_body: bool) -> bool:
        if self.path.partition("?")[0].rstrip("/") != HEALTH_PATH:
            return False
        body = json.dumps({"status": "ok", "app": "PayFlow", "routes": sorted(ROUTES)}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if include_body:
            self.wfile.write(body)
        return True

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store")  # always serve the current app files
        super().end_headers()

    def log_message(self, format: str, *args) -> None:  # keep pytest output clean
        pass


def start(port: int = DEFAULT_PORT, host: str = "127.0.0.1") -> ThreadingHTTPServer:
    """Start serving in a daemon thread and return the server (call .shutdown() to stop).

    Port 0 picks a free port: read it back from `server.server_address[1]`.
    """
    server = ThreadingHTTPServer((host, port), partial(Handler, directory=str(APP_DIR)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), partial(Handler, directory=str(APP_DIR)))
    print(f"PayFlow on http://127.0.0.1:{args.port} (demo@payflow.test / PayFlow123!). Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
