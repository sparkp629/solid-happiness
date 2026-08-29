import hashlib
import json
from pathlib import Path

from scripts.collect_haloscan import collect_response


def test_collection_saves_raw_response_and_traceable_manifest(tmp_path: Path) -> None:
    payload = {"keyword": "jilbab", "requested_data": ["metrics"]}
    response = {"success": True, "data": {"volume": None, "keyword": "jilbab"}}

    result = collect_response(
        output_dir=tmp_path,
        run_id="pilot-001",
        endpoint="/keywords/overview",
        payload=payload,
        response=response,
        status_code=200,
        duration_ms=123,
        api_key="secret-that-must-never-be-written",
    )

    raw_bytes = result.raw_path.read_bytes()
    manifest = json.loads(result.manifest_path.read_text(encoding="utf-8"))
    assert json.loads(raw_bytes) == response
    assert manifest["raw_sha256"] == hashlib.sha256(raw_bytes).hexdigest()
    assert manifest["endpoint"] == "/keywords/overview"
    assert manifest["parameters"] == payload
    assert manifest["market"] == "France"
    assert manifest["language"] == "fr"
    assert manifest["status_code"] == 200
    assert manifest["duration_ms"] == 123
    assert "secret-that-must-never-be-written" not in result.manifest_path.read_text()
    assert "secret-that-must-never-be-written" not in result.raw_path.read_text()


def test_collection_preserves_null_metrics(tmp_path: Path) -> None:
    result = collect_response(
        output_dir=tmp_path,
        run_id="pilot-002",
        endpoint="/keywords/bulk",
        payload={"keywords": ["abaya"]},
        response={"data": [{"keyword": "abaya", "volume": None, "cpc": None}]},
        status_code=200,
        duration_ms=1,
        api_key="secret",
    )

    saved = json.loads(result.raw_path.read_text(encoding="utf-8"))
    assert saved["data"][0]["volume"] is None
    assert saved["data"][0]["cpc"] is None
