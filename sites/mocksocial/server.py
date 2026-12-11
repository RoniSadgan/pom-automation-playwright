"""Serve the MockSocial practice app (sites/mocksocial/app/) on localhost.

    .venv/bin/python -m sites.mocksocial.server [--port 8765]

Clean paths map to pages: / and /login -> login.html, /feed -> feed.html, /settings -> settings.html.
The site's conftest starts it automatically for pytest; start it by hand for pom-scan.
"""

from __future__ import annotations

import argparse
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

APP_DIR = Path(__file__).parent / "app"
DEFAULT_PORT = 8765
ROUTES = {"/": "/login.html", "/login": "/login.html", "/feed": "/feed.html", "/settings": "/settings.html"}


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self) -> None:
        path, _, query = self.path.partition("?")
        self.path = ROUTES.get(path.rstrip("/") or "/", path) + (f"?{query}" if query else "")
        super().do_GET()

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store")  # always serve the current app files
        super().end_headers()

    def log_message(self, format: str, *args) -> None:  # keep pytest output clean
        pass


def start(port: int = DEFAULT_PORT, host: str = "127.0.0.1") -> ThreadingHTTPServer:
    """Start serving in a daemon thread and return the server (call .shutdown() to stop)."""
    server = ThreadingHTTPServer((host, port), partial(Handler, directory=str(APP_DIR)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), partial(Handler, directory=str(APP_DIR)))
    print(f"MockSocial on http://127.0.0.1:{args.port} (demo@mocksocial.test / Demo123!). Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
