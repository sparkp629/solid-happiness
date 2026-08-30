from pathlib import Path

from scripts.build_site import build_site


def test_build_copies_preview_assets(tmp_path: Path) -> None:
    build_site(Path("site"), tmp_path / "dist")
    output = tmp_path / "dist"
    assert {"index.html", "styles.css", "app.js"}.issubset({path.name for path in output.iterdir()})
    assert (output / "abaya" / "index.html").is_file()


def test_all_expected_routes_are_declared() -> None:
    script = Path("site/app.js").read_text(encoding="utf-8")
    for route in ("/", "/mode-islamique-femme/", "/abaya/", "/jilbab/", "/khimar/", "/vetement-musulman-homme/", "/qamis-homme/", "/djellaba-homme/"):
        assert f'"{route}"' in script


def test_preview_does_not_enable_checkout_or_collection_form() -> None:
    source = "\n".join(path.read_text(encoding="utf-8") for path in Path("site").iterdir())
    assert "add_to_cart" not in source
    assert "<form" not in source
    assert 'type="button" disabled' in source


def test_readme_lists_every_local_preview() -> None:
    readme = Path("README.md").read_text(encoding="utf-8")
    assert "npm run preview" in readme
    for route in ("/", "/mode-islamique-femme/", "/abaya/", "/jilbab/", "/khimar/", "/vetement-musulman-homme/", "/qamis-homme/", "/djellaba-homme/"):
        assert f"http://localhost:4173{route}" in readme


def test_codespaces_forwards_preview_port() -> None:
    config = Path(".devcontainer/devcontainer.json").read_text(encoding="utf-8")
    assert "4173" in config
    assert "npm run preview" in config
    assert Path(".vscode/tasks.json").is_file()
