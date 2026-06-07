"""Serve the AqionVox local MVP console on localhost:3000."""

from __future__ import annotations

import functools
import http.server
import pathlib
import socketserver


ROOT = pathlib.Path(__file__).resolve().parents[1]
PORT = 3000


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self) -> None:
        if self.path in {"", "/"}:
            self.path = "/web/index.html"
        super().do_GET()


def main() -> None:
    handler = functools.partial(Handler, directory=str(ROOT))
    with socketserver.TCPServer(("127.0.0.1", PORT), handler) as httpd:
        print(f"AqionVox MVP console: http://localhost:{PORT}/")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
