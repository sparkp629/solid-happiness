from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


TEMPLATE_FIELDS = {
    "brand.csv": [
        "brand_name",
        "official_url",
        "legal_entity",
        "contact_owner",
        "proof_reference",
        "status",
    ],
    "catalog.csv": [
        "sku",
        "product_name",
        "official_url",
        "category",
        "price_eur",
        "material",
        "sizes",
        "manufacturing_method",
        "proof_reference",
        "status",
    ],
    "unit-economics.csv": [
        "sku",
        "sale_price_eur",
        "product_cost_eur",
        "fulfilment_cost_eur",
        "affiliate_cost_eur",
        "other_variable_cost_eur",
        "margin_eur",
        "proof_reference",
        "status",
    ],
    "operations.csv": [
        "sku",
        "stock_units",
        "weekly_capacity_units",
        "production_delay_days",
        "delivery_delay_days",
        "return_rate_percent",
        "proof_reference",
        "status",
    ],
    "policies.csv": [
        "policy_type",
        "official_url",
        "summary",
        "effective_date",
        "proof_reference",
        "status",
    ],
    "offers.csv": [
        "offer_id",
        "offer_name",
        "offer_type",
        "current_or_hypothesis",
        "price_eur",
        "start_date",
        "end_date",
        "operational_constraint",
        "proof_reference",
        "status",
    ],
    "proofs.csv": [
        "proof_id",
        "proof_type",
        "source_path_or_url",
        "owner",
        "consent_status",
        "rights_status",
        "date_obtained",
        "scope",
        "status",
    ],
}

BLOCKING_FACTS = (
    ("brand.official_url", "URL officielle de la marque", "Commanditaire"),
    ("catalog.sku", "Catalogue et SKU", "Commerçant"),
    ("catalog.price", "Prix réels par SKU", "Commerçant"),
    ("economics.margin", "Coûts et marge par SKU", "Commerçant"),
    ("operations.stock", "Stocks par SKU", "Commerçant"),
    ("operations.capacity", "Capacité de confection", "Commerçant"),
    ("operations.delays", "Délais de confection et livraison", "Commerçant"),
    ("policies.returns", "Politique de retour", "Commerçant"),
    ("policies.guarantee", "Garantie réellement proposée", "Commerçant"),
    ("proofs.commercial", "Preuves commerciales qualifiées", "Commanditaire et commerçant"),
)

UNPROVEN_CLAIMS = (
    ("CLAIM-001", "Positionnement haut de gamme / luxe"),
    ("CLAIM-002", "Qualité haute couture ou irréprochable"),
    ("CLAIM-003", "Des centaines de clients depuis 2022"),
    ("CLAIM-004", "Hausse de prix de 300 à 400 %"),
    ("CLAIM-005", "Pochette en cuir incluse"),
    ("CLAIM-006", "Paiement fractionné disponible"),
    ("CLAIM-007", "Garantie ou absence de risque"),
    ("CLAIM-008", "Urgence liée au stock, à la capacité ou à une date"),
)


@dataclass(frozen=True)
class CommercialTruthResult:
    merchant_input_dir: Path
    artifact_dir: Path
    merchant_truth: Path
    claims_register: Path
    claims_markdown: Path
    upload_inventory: Path
    gate_result: Path


def _write_csv(
    path: Path, fields: list[str], rows: Sequence[Mapping[str, object]]
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def _ensure_templates(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    for filename, fields in TEMPLATE_FIELDS.items():
        path = directory / filename
        if not path.exists():
            _write_csv(path, fields, [])


def _inventory_uploads(root: Path, destination: Path) -> int:
    rows: list[dict[str, object]] = []
    uploads = root / "uploads"
    if uploads.exists():
        for path in sorted(item for item in uploads.iterdir() if item.is_file()):
            content = path.read_bytes()
            rows.append(
                {
                    "filename": path.name,
                    "relative_path": path.relative_to(root).as_posix(),
                    "bytes": len(content),
                    "sha256": hashlib.sha256(content).hexdigest(),
                    "rights_status": "INFORMATION_MANQUANTE",
                    "consent_status": "INFORMATION_MANQUANTE",
                    "proof_status": "NON_QUALIFIEE",
                    "scope": "A_CONFIRMER",
                }
            )
    _write_csv(
        destination,
        [
            "filename",
            "relative_path",
            "bytes",
            "sha256",
            "rights_status",
            "consent_status",
            "proof_status",
            "scope",
        ],
        rows,
    )
    return len(rows)


def _confirmed_brand_url(merchant_input_dir: Path) -> tuple[str, str] | None:
    path = merchant_input_dir / "brand.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            url = row.get("official_url", "").strip()
            status = row.get("status", "").strip()
            if url and status in {"DECISION_HUMAINE", "PROUVEE"}:
                return url, status
    return None


def _gate_decision(merchant_input_dir: Path) -> dict[str, object] | None:
    path = merchant_input_dir / "gate-decision.json"
    if not path.exists():
        return None
    decision = json.loads(path.read_text(encoding="utf-8"))
    if decision.get("decision") == "DEFER_PRODUCT_INFORMATION_FOR_SEO":
        return decision
    return None


def build_commercial_truth(root: Path, output_dir: Path) -> CommercialTruthResult:
    root = root.resolve()
    output_dir = output_dir.resolve()
    merchant_input_dir = output_dir / "inputs" / "merchant"
    artifact_dir = output_dir / "artifacts" / "01-commercial-truth"
    artifact_dir.mkdir(parents=True, exist_ok=True)
    _ensure_templates(merchant_input_dir)

    confirmed_brand = _confirmed_brand_url(merchant_input_dir)
    fact_rows: list[dict[str, object]] = []
    for fact_id, label, owner in BLOCKING_FACTS:
        if fact_id == "brand.official_url" and confirmed_brand:
            value, status = confirmed_brand
            fact_rows.append(
                {
                    "fact_id": fact_id,
                    "label": label,
                    "value": value,
                    "knowledge_status": status,
                    "proof_reference": "inputs/merchant/brand.csv",
                    "owner": owner,
                    "publication_status": "DOCUMENTE",
                }
            )
        else:
            fact_rows.append(
                {
                    "fact_id": fact_id,
                    "label": label,
                    "value": "",
                    "knowledge_status": "INFORMATION_MANQUANTE",
                    "proof_reference": "",
                    "owner": owner,
                    "publication_status": "BLOQUANT",
                }
            )
    missing_rows = [
        row for row in fact_rows if row["knowledge_status"] == "INFORMATION_MANQUANTE"
    ]
    merchant_truth = artifact_dir / "merchant-truth.csv"
    _write_csv(
        merchant_truth,
        [
            "fact_id",
            "label",
            "value",
            "knowledge_status",
            "proof_reference",
            "owner",
            "publication_status",
        ],
        fact_rows,
    )

    claim_rows = [
        {
            "claim_id": claim_id,
            "claim": claim,
            "status": "INTERDITE_FAUTE_PREUVE",
            "proof_owner": "A_ATTRIBUER",
            "proof_reference": "",
            "source_basis": "Sources stratégiques/créatives uniquement",
        }
        for claim_id, claim in UNPROVEN_CLAIMS
    ]
    claims_register = artifact_dir / "commercial-claims-register.csv"
    _write_csv(
        claims_register,
        ["claim_id", "claim", "status", "proof_owner", "proof_reference", "source_basis"],
        claim_rows,
    )
    claims_markdown = artifact_dir / "commercial-claims-register.md"
    lines = [
        "# Registre des claims commerciaux — Porte 1",
        "",
        "Aucun claim ci-dessous n’est publiable sans preuve contrôlable et propriétaire identifié.",
        "",
        "| ID | Claim | Statut |",
        "|---|---|---|",
    ]
    lines.extend(
        f"| `{row['claim_id']}` | {row['claim']} | `{row['status']}` |" for row in claim_rows
    )
    claims_markdown.write_text("\n".join(lines) + "\n", encoding="utf-8")

    upload_inventory = artifact_dir / "upload-inventory.csv"
    upload_count = _inventory_uploads(root, upload_inventory)
    generated_at = datetime.now(timezone.utc).isoformat()
    decision = _gate_decision(merchant_input_dir)
    gate_result = artifact_dir / "gate-result.json"
    gate_result.write_text(
        json.dumps(
            {
                "gate": 1,
                "status": (
                    "DEFERRED_BY_HUMAN_FOR_SEO_ONLY"
                    if decision
                    else "BLOCKED_MISSING_INFORMATION"
                ),
                "human_approval": "SCOPED_DECISION_RECORDED" if decision else "NOT_REQUESTED",
                "generated_at": generated_at,
                "blocking_errors": [row["fact_id"] for row in missing_rows],
                "missing_fact_count": len(missing_rows),
                "unproven_claim_count": len(claim_rows),
                "upload_count": upload_count,
                "qualified_proof_count": 0,
                "seo_analysis_allowed": bool(decision),
                "bofu_content_allowed": False,
                "human_decision": decision,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return CommercialTruthResult(
        merchant_input_dir=merchant_input_dir,
        artifact_dir=artifact_dir,
        merchant_truth=merchant_truth,
        claims_register=claims_register,
        claims_markdown=claims_markdown,
        upload_inventory=upload_inventory,
        gate_result=gate_result,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Construire le dossier de vérité commerciale de la porte 1.")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, default=Path.cwd())
    args = parser.parse_args()
    result = build_commercial_truth(args.root, args.output)
    print(result.gate_result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
