from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


BASE_URL = "https://api.haloscan.com/api"
OPENAPI_COMMIT = "9eb4e380ba0a4861358ee588474b6e10f6670b28"


@dataclass(frozen=True)
class CollectionResult:
    raw_path: Path
    manifest_path: Path


def _scrub_secret(value: Any, secret: str) -> Any:
    if isinstance(value, dict):
        return {key: _scrub_secret(item, secret) for key, item in value.items()}
    if isinstance(value, list):
        return [_scrub_secret(item, secret) for item in value]
    if isinstance(value, str) and secret:
        return value.replace(secret, "[REDACTED]")
    return value


def collect_response(
    *,
    output_dir: Path,
    run_id: str,
    endpoint: str,
    payload: dict[str, Any],
    response: Any,
    status_code: int,
    duration_ms: int,
    api_key: str,
) -> CollectionResult:
    safe_response = _scrub_secret(response, api_key)
    safe_payload = _scrub_secret(payload, api_key)
    payload_hash = hashlib.sha256(
        json.dumps(safe_payload, ensure_ascii=False, sort_keys=True).encode("utf-8")
    ).hexdigest()
    slug = endpoint.strip("/").replace("/", "-") or "root"
    run_dir = output_dir.resolve() / "inputs" / "haloscan" / run_id
    raw_dir = run_dir / "raw"
    manifest_dir = run_dir / "manifests"
    raw_dir.mkdir(parents=True, exist_ok=True)
    manifest_dir.mkdir(parents=True, exist_ok=True)
    raw_path = raw_dir / f"{slug}-{payload_hash[:12]}.json"
    manifest_path = manifest_dir / f"{slug}-{payload_hash[:12]}.json"

    raw_bytes = (
        json.dumps(safe_response, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    ).encode("utf-8")
    raw_path.write_bytes(raw_bytes)
    manifest = {
        "run_id": run_id,
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "market": "France",
        "language": "fr",
        "endpoint": endpoint,
        "method": "GET" if endpoint == "/user/credit" else "POST",
        "parameters": safe_payload,
        "openapi_commit": OPENAPI_COMMIT,
        "status_code": status_code,
        "duration_ms": duration_ms,
        "raw_path": raw_path.relative_to(output_dir.resolve()).as_posix(),
        "raw_sha256": hashlib.sha256(raw_bytes).hexdigest(),
    }
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return CollectionResult(raw_path=raw_path, manifest_path=manifest_path)


def call_api(
    *,
    output_dir: Path,
    run_id: str,
    endpoint: str,
    payload: dict[str, Any],
    api_key: str,
    timeout: int = 180,
) -> CollectionResult:
    if not api_key:
        raise ValueError("HALOSCAN_API_KEY is missing")
    method = "GET" if endpoint == "/user/credit" else "POST"
    body = None if method == "GET" else json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        f"{BASE_URL}{endpoint}",
        data=body,
        method=method,
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json",
            "haloscan-api-key": api_key,
            "User-Agent": "ismcouture-seo-research/1.0",
        },
    )
    started = time.monotonic()
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response_handle:
            status_code = response_handle.status
            response_body = response_handle.read()
    except urllib.error.HTTPError as error:
        status_code = error.code
        response_body = error.read()
    duration_ms = round((time.monotonic() - started) * 1000)
    try:
        response = json.loads(response_body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        response = {"non_json_body": response_body.decode("utf-8", "replace")}
    result = collect_response(
        output_dir=output_dir,
        run_id=run_id,
        endpoint=endpoint,
        payload=payload,
        response=response,
        status_code=status_code,
        duration_ms=duration_ms,
        api_key=api_key,
    )
    if status_code >= 400:
        raise RuntimeError(f"Haloscan {endpoint} returned HTTP {status_code}; response saved")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Collecter une réponse Haloscan brute et son manifeste.")
    parser.add_argument("endpoint", help="Chemin API, par exemple /keywords/overview")
    parser.add_argument("--payload", default="{}", help="Objet JSON envoyé au endpoint")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--output", type=Path, default=Path.cwd())
    args = parser.parse_args()
    payload = json.loads(args.payload)
    if not isinstance(payload, dict):
        raise ValueError("--payload must be a JSON object")
    result = call_api(
        output_dir=args.output,
        run_id=args.run_id,
        endpoint=args.endpoint,
        payload=payload,
        api_key=os.environ.get("HALOSCAN_API_KEY", ""),
    )
    print(result.manifest_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
