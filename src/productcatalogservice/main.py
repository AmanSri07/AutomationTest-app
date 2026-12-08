#!/usr/bin/env python3
"""Tiny HTTP status page for BuildPiper configuration testing."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from html import escape
import os

SERVICE_NAME = os.environ.get("SERVICE_NAME", "Product Catalog Service")
PORT = int(os.environ.get("PORT", "8080"))
APP_ENV = os.environ.get("APP_ENV", "not-set")
DEMO_MESSAGE = os.environ.get("DEMO_MESSAGE", "No runtime message configured")
DEMO_CONFIG = os.environ.get("DEMO_CONFIG", "ConfigMap value not configured")
DEMO_TOKEN = os.environ.get("DEMO_TOKEN", "")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/healthz", "/readyz"):
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"ok\n")
            return
        if self.path != "/" and self.path != "/index.html":
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"not found\n")
            return
        secret_status = "Configured (value hidden)" if DEMO_TOKEN else "Not configured"
        body = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(SERVICE_NAME)}</title><style>
body{{font-family:Arial,sans-serif;background:#f4f6f8;margin:0;padding:48px;color:#17202a}}
main{{max-width:720px;margin:auto;background:white;padding:36px;border-radius:14px;box-shadow:0 4px 18px #0001}}
h1{{color:#1457a6;margin-top:0}}.row{{padding:12px 0;border-top:1px solid #e7ebef}}.key{{font-weight:bold;display:inline-block;min-width:180px}}
.ok{{color:#16803c;font-weight:bold}}
</style></head><body><main>
<h1>{escape(SERVICE_NAME)}</h1><p class="ok">Application is running</p>
<div class="row"><span class="key">Environment</span>{escape(APP_ENV)}</div>
<div class="row"><span class="key">Runtime message</span>{escape(DEMO_MESSAGE)}</div>
<div class="row"><span class="key">ConfigMap value</span>{escape(DEMO_CONFIG)}</div>
<div class="row"><span class="key">Secret status</span>{escape(secret_status)}</div>
<div class="row"><span class="key">Health endpoint</span>/healthz</div>
<div class="row"><span class="key">Readiness endpoint</span>/readyz</div>
</main></body></html>"""
        data = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        print(f"[{SERVICE_NAME}] {fmt % args}", flush=True)

if __name__ == "__main__":
    print(f"Starting {SERVICE_NAME} on port {PORT}", flush=True)
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
