from __future__ import annotations

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import functools


ROOT = Path(__file__).resolve().parents[2]
PUBLIC = ROOT / "public"


def main() -> None:
    handler = functools.partial(SimpleHTTPRequestHandler, directory=str(PUBLIC))
    server = ThreadingHTTPServer(("127.0.0.1", 8000), handler)

    print("MoonRock Instruments site running at http://127.0.0.1:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
