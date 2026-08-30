from __future__ import annotations

import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "site"
OUTPUT = ROOT / "dist"
ROUTES = (
    "mode-islamique-femme",
    "abaya",
    "jilbab",
    "khimar",
    "vetement-musulman-homme",
    "qamis-homme",
    "djellaba-homme",
)


def build_site(source: Path = SOURCE, output: Path = OUTPUT) -> None:
    if not (source / "index.html").is_file():
        raise FileNotFoundError("site/index.html est requis")
    if output.exists():
        shutil.rmtree(output)
    shutil.copytree(source, output)
    shell = (source / "index.html").read_text(encoding="utf-8")
    for route in ROUTES:
        route_dir = output / route
        route_dir.mkdir()
        (route_dir / "index.html").write_text(shell, encoding="utf-8")


if __name__ == "__main__":
    build_site()
    print(f"Aperçu construit dans {OUTPUT}")
