"""Offline-first Vilnius Quest and read-only memory graph server.
Run from the repository root: python -m app.server
"""
from __future__ import annotations
import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from .itinerary import build_itinerary
from .memory_graph import memory_graph

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "app" / "static"
MEMORY = ROOT / "memory"
PLACES = json.loads((ROOT / "app" / "data" / "vilnius_places.json").read_text(encoding="utf-8"))
IDS = {item["id"]: item for item in PLACES}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC), **kwargs)

    def json(self, body, status=200):
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "http://127.0.0.1")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path in ("/api/health", "/api/status"):
            return self.json({"ok": True, "app": "Vilnius Quest", "places": len(PLACES), "memory_root": "memory/"})
        if url.path == "/api/places":
            return self.json({"places": PLACES, "note": "Coordinates are approximate; map is schematic, not a road map."})
        if url.path == "/api/itinerary":
            raw = parse_qs(url.query).get("ids", [""])[0]
            ids = [id.strip() for id in raw.split(",") if id.strip()]
            if len(ids) > 10 or len(ids) != len(set(ids)) or any(i not in IDS for i in ids):
                return self.json({"error": "Use up to 10 distinct known place IDs"}, 400)
            selected = [IDS[i] for i in ids]
            try:
                result = build_itinerary(selected)
            except NotImplementedError:
                result = {"ready": False, "segments": [], "total_km": None, "unit": "km", "method": "straight-line",
                          "message": "Distance feature not implemented yet. Complete Exercise 2."}
            return self.json({"places": ids, **result})
        if url.path == "/api/memory/graph":
            return self.json(memory_graph(MEMORY))
        if url.path in ("/", "/viewer", "/index.html"):
            self.path = "/index.html"  # one integrated app, two interactive tabs
        return super().do_GET()


def main():
    parser = argparse.ArgumentParser(description="Serve Vilnius Quest and the Markdown memory viewer")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        print(f"Vilnius Quest: http://127.0.0.1:{args.port}", flush=True)
        print("Ctrl+C to stop. No API key or external LLM is required for this app.", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped")


if __name__ == "__main__":
    main()
