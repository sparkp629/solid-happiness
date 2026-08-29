from pathlib import Path

import pytest

from scripts.build_recap import production_allowed, validate_page_ideas


def test_page_idea_must_not_exceed_500_characters() -> None:
    validate_page_ideas({"HOME": "a" * 500})

    with pytest.raises(ValueError, match="HOME.*501"):
        validate_page_ideas({"HOME": "a" * 501})


def test_recap_never_authorizes_production_without_explicit_order(tmp_path: Path) -> None:
    recap = tmp_path / "Recap.md"
    recap.write_text("# Recap\n", encoding="utf-8")

    assert production_allowed(recap, explicit_production_order=False) is False
    assert production_allowed(recap, explicit_production_order=True) is True
