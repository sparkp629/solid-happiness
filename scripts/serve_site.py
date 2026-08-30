from __future__ import annotations

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from scripts.build_site import OUTPUT, build_site


def main() -> None:
    parser = argparse.ArgumentParser(description="Construire et servir l’aperçu local Ismcouture.")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", default=4173, type=int)
    args = parser.parse_args()

    build_site()
    handler = partial(SimpleHTTPRequestHandler, directory=str(OUTPUT))
    server = ThreadingHTTPServer((args.host, args.port), handler)
    print(f"Aperçu disponible sur http://localhost:{args.port}/", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
