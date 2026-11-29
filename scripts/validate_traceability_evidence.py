#!/usr/bin/env python3
"""Validate a traceability evidence report without equating links with testability."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "references/traceability-evidence.schema.json"


def validate(path: Path) -> tuple[list[str], dict[str, int]]:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    report = json.loads(path.read_text(encoding="utf-8"))
    errors = [e.message for e in Draft202012Validator(schema).iter_errors(report)]
    requirements = report.get("requirements", []) if isinstance(report, dict) else []
    requirements = [r for r in requirements if isinstance(r, dict)] if isinstance(requirements, list) else []
    ids = [item.get("requirement_id") for item in requirements if isinstance(item, dict)]
    if len(ids) != len(set(ids)):
        errors.append("requirement_id values must be unique")
    counts = {
        "requirements": len(requirements),
        "goal_linked": sum(bool(x.get("business_goal_ids")) for x in requirements),
        "design_linked": sum(bool(x.get("design_ids")) for x in requirements),
        "test_linked": sum(bool(x.get("test_case_ids")) for x in requirements),
        "oracle_executable": sum(x.get("oracle_status") == "executable" for x in requirements),
        "open_owner_decisions": sum(bool(x.get("open_owner_decisions")) for x in requirements),
        "executed": sum(x.get("execution_status") != "not_run" for x in requirements),
    }
    return errors, counts


def check_observations(report_path: Path, receipt_path: Path) -> list[str]:
    """Check a named local receipt for each asserted pass; never grant release."""
    report = json.loads(report_path.read_text(encoding="utf-8"))
    requirements = report["requirements"]
    if not requirements:
        return ["empty requirement set"]
    receipts = json.loads(receipt_path.read_text(encoding="utf-8"))
    if not isinstance(receipts, dict):
        return ["expected test IDs mapped to local receipts"]
    root = receipt_path.resolve().parent
    errors = []
    for item in requirements:
        req = item["requirement_id"]
        if (item["execution_status"] != "passed" or item["oracle_status"] != "executable"
                or item["open_owner_decisions"] or not item["test_case_ids"]
                or not item["business_goal_ids"] or not item["design_ids"]):
            errors.append(f"{req}: incomplete evidence or open decision")
            continue
        for test_id in item["test_case_ids"]:
            entry = receipts.get(test_id)
            if not isinstance(entry, dict):
                errors.append(f"{req}: missing receipt for {test_id}")
                continue
            name = entry.get("file")
            if not isinstance(name, str) or Path(name).is_absolute():
                errors.append(f"{test_id}: expected relative receipt filename")
                continue
            path = (root / name).resolve()
            if not path.is_relative_to(root) or not path.is_file():
                errors.append(f"{test_id}: receipt outside evidence directory or unavailable")
                continue
            data = path.read_bytes()
            if hashlib.sha256(data).hexdigest() != entry.get("sha256"):
                errors.append(f"{test_id}: receipt digest mismatch")
                continue
            observation = json.loads(data)
            if (not isinstance(observation, dict) or observation.get("test_case_id") != test_id
                    or observation.get("status") != "passed"
                    or not isinstance(observation.get("observed"), str)
                    or not observation["observed"].strip()):
                errors.append(f"{test_id}: no matching passing observation")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--observations", type=Path, help="verify passing assertions against local hashed receipts")
    args = parser.parse_args()
    try:
        errors, counts = validate(args.report)
        if args.observations and not errors:
            errors.extend(check_observations(args.report, args.observations))
    except (OSError, ValueError, TypeError) as exc:
        print(f"ERROR: {exc}")
        return 2
    print(json.dumps(counts, sort_keys=True))
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
