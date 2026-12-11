#!/usr/bin/env python3
"""Local preview server that behaves like the live subdomains.

  http://localhost:5178               -> dist/root      (main domain)
  http://dental.localhost:5178        -> dist/dental
  http://roofing.localhost:5178       -> dist/roofing
  ... one subdomain per folder in dist/

Browsers send *.localhost to your own computer, so no setup is needed.
Usage:  python3 build.py && python3 serve.py
"""
import functools
import http.server
import sys
from pathlib import Path

DIST = Path(__file__).resolve().parent / "dist"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 5178


class Handler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        host = (self.headers.get("Host") or "").split(":")[0]
        sub = host.split(".")[0] if host.count(".") >= 1 else ""
        folder = DIST / sub if sub and (DIST / sub).is_dir() else DIST / "root"
        rel = Path(super().translate_path(path)).relative_to(Path.cwd())
        return str(folder / rel)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


if __name__ == "__main__":
    if not DIST.exists():
        sys.exit("Run python3 build.py first.")
    sites = sorted(p.name for p in DIST.iterdir() if p.is_dir() and p.name != "root")
    print(f"Main site:  http://localhost:{PORT}")
    for s in sites:
        print(f"{s:<11} http://{s}.localhost:{PORT}")
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), functools.partial(Handler)).serve_forever()
