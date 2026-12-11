#!/usr/bin/env python3
"""Local preview server for the built pages in dist/.

  http://localhost:5178/                -> main page
  http://localhost:5178/dental/         -> dental landing page
  http://localhost:5178/roofing/        -> roofing landing page
  ... one path per folder in dist/

Usage:  python3 build.py && python3 serve.py [port]
"""
import functools
import http.server
import sys
from pathlib import Path

DIST = Path(__file__).resolve().parent / "dist"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 5178


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


if __name__ == "__main__":
    if not DIST.exists():
        sys.exit("Run python3 build.py first.")
    pages = sorted(p.name for p in DIST.iterdir() if (p / "index.html").exists())
    print(f"{'main':<13} http://localhost:{PORT}/")
    for p in pages:
        print(f"{p:<13} http://localhost:{PORT}/{p}/")
    handler = functools.partial(Handler, directory=str(DIST))
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler).serve_forever()
