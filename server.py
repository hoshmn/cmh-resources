#!/usr/bin/env python3
"""Serve the CMH Resource Map locally: python3 server.py [port]"""
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
handler = partial(SimpleHTTPRequestHandler, directory=str(Path(__file__).parent))
print(f"Serving on http://localhost:{port}")
ThreadingHTTPServer(("127.0.0.1", port), handler).serve_forever()
