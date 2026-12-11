"""
serve.py — preview your portfolio on your own computer.

    python serve.py

It builds the site, opens http://localhost:8000 in your browser, and
re-builds automatically whenever you change something in data/ or images/.
Just refresh the browser to see the change. Press Ctrl + C to stop.
"""

from __future__ import annotations

import functools
import http.server
import subprocess
import sys
import threading
import time
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PORT = 8000
WATCH = [ROOT / "data", ROOT / "images"]


def build() -> None:
    subprocess.run([sys.executable, str(ROOT / "build.py"), "--offline"], cwd=ROOT)


def snapshot() -> dict:
    state = {}
    for folder in WATCH:
        if folder.exists():
            for f in folder.rglob("*"):
                if f.is_file() and f.name != "github_cache.json" and "_thumbs" not in f.parts:
                    state[str(f)] = f.stat().st_mtime
    return state


def watch() -> None:
    last = snapshot()
    while True:
        time.sleep(1)
        now = snapshot()
        if now != last:
            print("\n🔄 Change detected — rebuilding...")
            build()
            last = snapshot()


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):  # keep the terminal tidy
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")  # always show the latest version
        super().end_headers()


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # emoji-safe on Windows
    subprocess.run([sys.executable, str(ROOT / "build.py")], cwd=ROOT)  # first build also refreshes GitHub
    threading.Thread(target=watch, daemon=True).start()
    handler = functools.partial(QuietHandler, directory=str(ROOT))
    with http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler) as httpd:
        url = f"http://localhost:{PORT}/index.html"
        print(f"\n📚 Your portfolio is running at {url}")
        print("   Leave this window open. Press Ctrl + C to stop.\n")
        webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n👋 Stopped.")


if __name__ == "__main__":
    main()
