from pathlib import Path
import csv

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


def test_published_recap_mirrors_gate_artifact() -> None:
    assert Path("Recap.md").read_bytes() == Path("artifacts/10-recap/Recap.md").read_bytes()


def test_experiment_register_has_nine_unique_testable_entries() -> None:
    with Path("artifacts/08-funnel/experimentation-plan.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))

    assert len(rows) == 9
    assert len({row["id"] for row in rows}) == 9
    assert all(row["primary_metric"] and row["guardrail"] and row["decision_rule"] for row in rows)
