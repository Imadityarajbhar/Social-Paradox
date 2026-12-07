#!/usr/bin/env python3
"""Preview server for the Social Paradox static site.

Serves /home/z/my-project/social-paradox-website on 0.0.0.0:3000 and sends
Cache-Control: no-store for HTML documents so the preview always reflects
the latest build (the old stock http.server allowed heuristic caching, which
is why the public preview kept showing the previous version).
"""
import os
import http.server
import socketserver
import functools

_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.join(_BASE, "social-paradox-website") if os.path.isdir(os.path.join(_BASE, "social-paradox-website")) else _BASE
PORT = 3000


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        path = self.path.split("?", 1)[0]
        if path == "/" or path.endswith(".html") or path.endswith(".xml") or path.endswith(".txt"):
            self.send_header("Cache-Control", "no-store, must-revalidate")
            self.send_header("Pragma", "no-cache")
            self.send_header("Expires", "0")
        super().end_headers()

    def log_message(self, fmt, *args):
        pass  # keep the log file quiet


if __name__ == "__main__":
    handler = functools.partial(NoCacheHandler, directory=ROOT)
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("0.0.0.0", PORT), handler) as httpd:
        print(f"serving {ROOT} on http://0.0.0.0:{PORT} (no-cache for HTML)")
        httpd.serve_forever()
