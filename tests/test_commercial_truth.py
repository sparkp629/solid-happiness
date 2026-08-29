import csv
import json
from pathlib import Path

from scripts.build_commercial_truth import build_commercial_truth


REQUIRED_TEMPLATES = {
    "brand.csv",
    "catalog.csv",
    "unit-economics.csv",
    "operations.csv",
    "policies.csv",
    "offers.csv",
    "proofs.csv",
}


def test_gate_one_is_blocked_when_required_merchant_facts_are_missing(tmp_path: Path) -> None:
    result = build_commercial_truth(tmp_path, tmp_path / "out")

    gate = json.loads(result.gate_result.read_text(encoding="utf-8"))
    claims = list(csv.DictReader(result.claims_register.open(encoding="utf-8")))

    assert gate["gate"] == 1
    assert gate["status"] == "BLOCKED_MISSING_INFORMATION"
    assert gate["human_approval"] == "NOT_REQUESTED"
    assert gate["blocking_errors"]
    assert claims
    assert {row["status"] for row in claims} == {"INTERDITE_FAUTE_PREUVE"}


def test_build_creates_all_merchant_input_templates(tmp_path: Path) -> None:
    result = build_commercial_truth(tmp_path, tmp_path / "out")

    assert REQUIRED_TEMPLATES <= {path.name for path in result.merchant_input_dir.iterdir()}
    catalog_header = next(csv.reader((result.merchant_input_dir / "catalog.csv").open(encoding="utf-8")))
    assert {"sku", "product_name", "official_url", "price_eur", "material", "sizes", "proof_reference"} <= set(catalog_header)


def test_uploads_are_inventoried_but_never_qualified_as_proof_automatically(tmp_path: Path) -> None:
    uploads = tmp_path / "uploads"
    uploads.mkdir()
    (uploads / "photo.jpg").write_bytes(b"not-a-real-jpeg")
    (uploads / "capture.png").write_bytes(b"not-a-real-png")

    result = build_commercial_truth(tmp_path, tmp_path / "out")
    rows = list(csv.DictReader(result.upload_inventory.open(encoding="utf-8")))

    assert len(rows) == 2
    assert {row["filename"] for row in rows} == {"photo.jpg", "capture.png"}
    assert all(row["sha256"] for row in rows)
    assert {row["rights_status"] for row in rows} == {"INFORMATION_MANQUANTE"}
    assert {row["proof_status"] for row in rows} == {"NON_QUALIFIEE"}


def test_current_offer_is_not_converted_from_strategy_hypotheses(tmp_path: Path) -> None:
    (tmp_path / "New Strategy.md").write_text(
        "Hausse de prix, luxe, pochette cuir et paiement fractionné.", encoding="utf-8"
    )

    result = build_commercial_truth(tmp_path, tmp_path / "out")
    offers = list(csv.DictReader((result.merchant_input_dir / "offers.csv").open(encoding="utf-8")))

    assert offers == []


def test_human_confirmed_official_url_resolves_only_the_brand_url_fact(
    tmp_path: Path,
) -> None:
    merchant = tmp_path / "inputs" / "merchant"
    merchant.mkdir(parents=True)
    (merchant / "brand.csv").write_text(
        "brand_name,official_url,legal_entity,contact_owner,proof_reference,status\n"
        "Ismcouture,https://ismcouture.com,,,Confirmation utilisateur,DECISION_HUMAINE\n",
        encoding="utf-8",
    )

    result = build_commercial_truth(tmp_path, tmp_path)
    gate = json.loads(result.gate_result.read_text(encoding="utf-8"))
    facts = list(csv.DictReader(result.merchant_truth.open(encoding="utf-8")))
    brand_fact = next(row for row in facts if row["fact_id"] == "brand.official_url")

    assert "brand.official_url" not in gate["blocking_errors"]
    assert gate["missing_fact_count"] == 9
    assert brand_fact["knowledge_status"] == "DECISION_HUMAINE"
    assert brand_fact["value"] == "https://ismcouture.com"


def test_human_can_defer_product_information_for_seo_only(tmp_path: Path) -> None:
    merchant = tmp_path / "inputs" / "merchant"
    merchant.mkdir(parents=True)
    (merchant / "gate-decision.json").write_text(
        json.dumps(
            {
                "decision": "DEFER_PRODUCT_INFORMATION_FOR_SEO",
                "decided_by": "Affilié Ismcouture",
                "statement": "Continuer sans les informations produits du commerçant.",
            }
        ),
        encoding="utf-8",
    )

    result = build_commercial_truth(tmp_path, tmp_path)
    gate = json.loads(result.gate_result.read_text(encoding="utf-8"))

    assert gate["status"] == "DEFERRED_BY_HUMAN_FOR_SEO_ONLY"
    assert gate["seo_analysis_allowed"] is True
    assert gate["bofu_content_allowed"] is False
    assert gate["missing_fact_count"] == 10
