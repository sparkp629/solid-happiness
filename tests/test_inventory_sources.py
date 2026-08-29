import csv
import hashlib
import json
from pathlib import Path

import pytest

from scripts.inventory_sources import SOURCE_DEFINITIONS, build_inventory


EXPECTED_CANONICAL_FILES = {
    "Task.md",
    "New Strategy.md",
    "Copy.md",
    "4 - bulldozer.md",
    "2bulldozer-ismcouture.md",
    "5 bulldozer et variantes.md",
    "Final-Prompt-Variante.md",
    "TitlesMagnetico.md",
    "Matière brute ismcouture.txt",
}


def write_all_sources(root: Path) -> None:
    for definition in SOURCE_DEFINITIONS:
        (root / definition.filename).write_text(
            f"contenu de {definition.filename}\n", encoding="utf-8"
        )


def test_inventory_records_every_canonical_source_and_hash(tmp_path: Path) -> None:
    write_all_sources(tmp_path)

    result = build_inventory(tmp_path, tmp_path / "out")

    rows = list(csv.DictReader(result.source_map.open(encoding="utf-8")))
    assert {row["canonical_name"] for row in rows} == EXPECTED_CANONICAL_FILES
    assert all(row["state"] == "PRESENT_NON_EMPTY" for row in rows)
    task_bytes = (tmp_path / "Task.md").read_bytes()
    task_row = next(row for row in rows if row["canonical_name"] == "Task.md")
    assert task_row["sha256"] == hashlib.sha256(task_bytes).hexdigest()


def test_inventory_preserves_original_bytes_in_frozen_copies(tmp_path: Path) -> None:
    write_all_sources(tmp_path)
    original = "Texte accentué — inchangé\n".encode()
    (tmp_path / "Task.md").write_bytes(original)

    result = build_inventory(tmp_path, tmp_path / "out")

    assert (result.originals_dir / "Task.md").read_bytes() == original


def test_inventory_registers_confirmed_aliases_and_nomenclature(tmp_path: Path) -> None:
    write_all_sources(tmp_path)

    result = build_inventory(tmp_path, tmp_path / "out")

    aliases = json.loads(result.aliases.read_text(encoding="utf-8"))
    assert aliases["Copy avancée.md"]["canonical"] == "Copy.md"
    assert aliases["6 Final Prompt Variantes.md"]["canonical"] == "Final-Prompt-Variante.md"
    assert aliases["2bulldozer-ismcouture.md#L173-L432"]["canonical"] == "5 bulldozer et variantes.md"
    assert aliases["2bulldozer-ismcouture.md#L173-L432"]["status"] == "DECISION_HUMAINE_CONFIRMEE"


def test_inventory_blocks_when_a_required_source_is_empty(tmp_path: Path) -> None:
    write_all_sources(tmp_path)
    (tmp_path / "Copy.md").write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="Copy.md.*EMPTY"):
        build_inventory(tmp_path, tmp_path / "out")


def test_inventory_emits_gate_zero_registers(tmp_path: Path) -> None:
    write_all_sources(tmp_path)

    result = build_inventory(tmp_path, tmp_path / "out")

    expected = {
        "inventory.md",
        "conflicts.csv",
        "missing-dependencies.csv",
        "risk-passages.csv",
        "numbering-map.csv",
        "gate-result.json",
    }
    assert expected <= {path.name for path in result.artifact_dir.iterdir()}
    gate = json.loads((result.artifact_dir / "gate-result.json").read_text(encoding="utf-8"))
    assert gate["gate"] == 0
    assert gate["status"] == "READY_FOR_HUMAN_VALIDATION"
    assert gate["human_approval"] == "PENDING"
