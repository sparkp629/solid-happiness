from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path


@dataclass(frozen=True)
class SourceDefinition:
    filename: str
    role: str
    priority: int


SOURCE_DEFINITIONS = (
    SourceDefinition("Task.md", "Cahier des charges SEO et segments", 3),
    SourceDefinition("New Strategy.md", "Contexte et pistes commerciales", 8),
    SourceDefinition("Copy.md", "Techniques de persuasion", 9),
    SourceDefinition("4 - bulldozer.md", "Structure source à trous", 5),
    SourceDefinition("2bulldozer-ismcouture.md", "Exemples exploratoires et source de nomenclature", 7),
    SourceDefinition("5 bulldozer et variantes.md", "Nomenclature clarifiée", 6),
    SourceDefinition("Final-Prompt-Variante.md", "Règles de sélection et traçabilité", 4),
    SourceDefinition("TitlesMagnetico.md", "Règles de titrage après rédaction", 11),
    SourceDefinition("Matière brute ismcouture.txt", "Matière créative non factuelle", 10),
)

ALIASES = {
    "Copy avancée.md": {
        "canonical": "Copy.md",
        "status": "ALIAS_HISTORIQUE_CONFIRME",
        "reason": "Le contenu des techniques de persuasion est désormais dans Copy.md.",
    },
    "4bulldozer.md": {
        "canonical": "4 - bulldozer.md",
        "status": "ALIAS_DECLARE",
        "reason": "Divergence historique de nom.",
    },
    "variantes.md": {
        "canonical": "5 bulldozer et variantes.md",
        "status": "ALIAS_DECLARE",
        "reason": "Divergence historique de nom.",
    },
    "6 Final Prompt Variantes.md": {
        "canonical": "Final-Prompt-Variante.md",
        "status": "ALIAS_DECLARE",
        "reason": "Divergence historique de nom.",
    },
    "2bulldozer-ismcouture.md#L173-L432": {
        "canonical": "5 bulldozer et variantes.md",
        "status": "DECISION_HUMAINE_CONFIRMEE",
        "reason": "Bloc source de la nomenclature, clarifié dans le fichier 5.",
    },
}

RISK_TERMS = {
    "violence_terrorisme": ("terror", "kamikaze", "kalashnikov", "attentat", "ennemis"),
    "claim_religieux": ("hadith", "allah", "proph", "religieu", "authentification"),
    "claim_commercial": ("haut de gamme", "haute couture", "garantie", "centaines", "depuis 2022"),
    "urgence_rarete": ("trop tard", "ne va pas rester", "raret", "compte à rebours"),
    "prix_placeholder": ("... €", "...€", "prix"),
}


@dataclass(frozen=True)
class InventoryResult:
    output_dir: Path
    originals_dir: Path
    source_map: Path
    aliases: Path
    artifact_dir: Path


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def _line_count(content: bytes) -> int:
    return len(content.decode("utf-8").splitlines())


def _risk_rows(root: Path) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for definition in SOURCE_DEFINITIONS:
        path = root / definition.filename
        if not path.exists() or path.stat().st_size == 0:
            continue
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            normalized = line.casefold()
            for category, terms in RISK_TERMS.items():
                matches = sorted(term for term in terms if term in normalized)
                if matches:
                    rows.append(
                        {
                            "source": definition.filename,
                            "line": line_number,
                            "category": category,
                            "matched_terms": "|".join(matches),
                            "status": "A_REVOIR",
                            "excerpt": line[:500],
                        }
                    )
    return rows


def build_inventory(root: Path, output_dir: Path) -> InventoryResult:
    root = root.resolve()
    output_dir = output_dir.resolve()
    originals_dir = output_dir / "sources" / "originals"
    artifact_dir = output_dir / "artifacts" / "00-inventory"
    originals_dir.mkdir(parents=True, exist_ok=True)
    artifact_dir.mkdir(parents=True, exist_ok=True)

    source_rows: list[dict[str, object]] = []
    invalid: list[str] = []
    for definition in SOURCE_DEFINITIONS:
        source = root / definition.filename
        if not source.exists():
            state, content = "MISSING", b""
            invalid.append(f"{definition.filename}: MISSING")
        else:
            content = source.read_bytes()
            state = "PRESENT_NON_EMPTY" if content else "EMPTY"
            if not content:
                invalid.append(f"{definition.filename}: EMPTY")
            else:
                destination = originals_dir / definition.filename
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, destination)
        source_rows.append(
            {
                "canonical_name": definition.filename,
                "role": definition.role,
                "priority": definition.priority,
                "state": state,
                "bytes": len(content),
                "lines": _line_count(content) if content else 0,
                "sha256": _sha256(content) if content else "",
                "source_path": definition.filename,
                "frozen_path": f"sources/originals/{definition.filename}",
            }
        )

    if invalid:
        raise ValueError("; ".join(invalid))

    source_map = output_dir / "sources" / "source-map.csv"
    _write_csv(
        source_map,
        ["canonical_name", "role", "priority", "state", "bytes", "lines", "sha256", "source_path", "frozen_path"],
        source_rows,
    )
    aliases_path = output_dir / "sources" / "aliases.json"
    aliases_path.write_text(json.dumps(ALIASES, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "knowledge_status": "DONNEE_MESUREE",
        "sources": source_rows,
    }
    (output_dir / "sources" / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    _write_csv(
        artifact_dir / "conflicts.csv",
        ["id", "topic", "higher_priority_source", "lower_priority_source", "resolution", "status"],
        [
            {
                "id": "CONFLICT-001",
                "topic": "Nomenclature originale et clarifiée",
                "higher_priority_source": "5 bulldozer et variantes.md",
                "lower_priority_source": "2bulldozer-ismcouture.md#L173-L432",
                "resolution": "Utiliser le fichier 5 comme nomenclature; conserver la référence au bloc source.",
                "status": "DECISION_HUMAINE_CONFIRMEE",
            },
            {
                "id": "CONFLICT-002",
                "topic": "Discrétion, visibilité, appartenance et luxe",
                "higher_priority_source": "Task.md",
                "lower_priority_source": "Matière brute ismcouture.txt",
                "resolution": "Séparer les promesses et les tester; ne pas les fusionner par défaut.",
                "status": "A_TESTER_PAR_DONNEES",
            },
        ],
    )
    _write_csv(
        artifact_dir / "missing-dependencies.csv",
        ["id", "dependency", "required_for", "status", "owner"],
        [
            {"id": "MISS-001", "dependency": "URLs marque/produits/concurrents", "required_for": "Portes 1-2", "status": "INFORMATION_MANQUANTE", "owner": "Commanditaire"},
            {"id": "MISS-002", "dependency": "Catalogue, coûts, marges, stocks, capacité, délais, retours, garanties", "required_for": "Porte 1 et BOFU", "status": "INFORMATION_MANQUANTE", "owner": "Commerçant"},
            {"id": "MISS-003", "dependency": "Liste fermée de sources religieuses autorisées", "required_for": "Revue religieuse", "status": "INFORMATION_MANQUANTE", "owner": "Commanditaire"},
            {"id": "MISS-004", "dependency": "Droits et consentements des fichiers uploads", "required_for": "Usage probatoire/publication", "status": "INFORMATION_MANQUANTE", "owner": "Commanditaire"},
        ],
    )
    _write_csv(
        artifact_dir / "risk-passages.csv",
        ["source", "line", "category", "matched_terms", "status", "excerpt"],
        _risk_rows(root),
    )
    _write_csv(
        artifact_dir / "numbering-map.csv",
        ["source_reference", "canonical_reference", "status", "note"],
        [
            {"source_reference": "2bulldozer-ismcouture.md#L173-L432", "canonical_reference": "5 bulldozer et variantes.md#L1-L258", "status": "DECISION_HUMAINE_CONFIRMEE", "note": "Nomenclature source vers version clarifiée."},
            {"source_reference": "4 - bulldozer.md#CTA-33", "canonical_reference": "5 bulldozer et variantes.md#32", "status": "CORRESPONDANCE_A_VERIFIER", "note": "Collision CTA/Immersion dans les sources."},
            {"source_reference": "4 - bulldozer.md#ABL-35-36", "canonical_reference": "5 bulldozer et variantes.md#33", "status": "CORRESPONDANCE_A_VERIFIER", "note": "Regroupement ABL."},
            {"source_reference": "4 - bulldozer.md#RAPPEL-37", "canonical_reference": "5 bulldozer et variantes.md#34", "status": "CORRESPONDANCE_A_VERIFIER", "note": "Décalage de numérotation."},
        ],
    )
    inventory_lines = [
        "# Inventaire des sources — Porte 0",
        "",
        f"Collecte UTC : {manifest['generated_at']}",
        "",
        "| Source canonique | Rôle | Priorité | État | SHA-256 |",
        "|---|---|---:|---|---|",
    ]
    inventory_lines.extend(
        f"| `{row['canonical_name']}` | {row['role']} | {row['priority']} | {row['state']} | `{row['sha256']}` |"
        for row in source_rows
    )
    inventory_lines.extend(
        [
            "",
            "## Décisions enregistrées",
            "",
            "- `5 bulldozer et variantes.md` est la nomenclature clarifiée issue de `2bulldozer-ismcouture.md#L173-L432`.",
            "- `Copy.md` est canonique; `Copy avancée.md` est un alias historique.",
            "- Les copies de `sources/originals/` sont figées et identiques octet pour octet.",
            "",
            "## État de porte",
            "",
            "Prête pour validation humaine; aucune porte ultérieure n'est validée par ce document.",
        ]
    )
    (artifact_dir / "inventory.md").write_text("\n".join(inventory_lines) + "\n", encoding="utf-8")
    gate_result = {
        "gate": 0,
        "status": "READY_FOR_HUMAN_VALIDATION",
        "human_approval": "PENDING",
        "generated_at": manifest["generated_at"],
        "source_count": len(source_rows),
        "blocking_errors": [],
        "open_dependencies": 4,
    }
    (artifact_dir / "gate-result.json").write_text(
        json.dumps(gate_result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return InventoryResult(output_dir, originals_dir, source_map, aliases_path, artifact_dir)


def main() -> int:
    parser = argparse.ArgumentParser(description="Figer et inventorier les sources du projet.")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, default=Path.cwd())
    args = parser.parse_args()
    result = build_inventory(args.root, args.output)
    print(result.artifact_dir / "inventory.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
