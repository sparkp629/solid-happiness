from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def validate_page_ideas(page_ideas: dict[str, str]) -> None:
    for page_id, idea in page_ideas.items():
        length = len(idea)
        if length > 500:
            raise ValueError(f"{page_id} idea has {length} characters; maximum is 500")


def production_allowed(recap_path: Path, *, explicit_production_order: bool) -> bool:
    return recap_path.is_file() and explicit_production_order


def recap_sha256(recap_path: Path) -> str:
    return hashlib.sha256(recap_path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Valider les idées de pages et le verrou de production du Recap.")
    parser.add_argument("--recap", type=Path, required=True)
    parser.add_argument("--page-ideas", type=Path, required=True)
    parser.add_argument("--production-order", action="store_true")
    args = parser.parse_args()
    ideas = json.loads(args.page_ideas.read_text(encoding="utf-8"))
    if not isinstance(ideas, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in ideas.items()):
        raise ValueError("page ideas must be a JSON object of string values")
    validate_page_ideas(ideas)
    result = {
        "recap_sha256": recap_sha256(args.recap),
        "page_idea_count": len(ideas),
        "production_allowed": production_allowed(
            args.recap, explicit_production_order=args.production_order
        ),
    }
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
