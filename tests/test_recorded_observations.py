import hashlib
import json
from pathlib import Path

from scripts.validate_traceability_evidence import check_observations


def test_observed_pass_and_missing_user_trial(tmp_path):
    folder = Path(__file__).resolve().parents[1] / "docs/kaizen/2026-11-29-data-science-text-analytics-production-ml"
    checked = folder / "checked-requirement.json"
    evidence = folder / "receipts.json"
    assert not check_observations(checked, evidence)
    assert check_observations(folder / "traceability.json", evidence)
    source = tmp_path / "obs.json"
    manifest = tmp_path / "receipts.json"
    for result, file, corrupt in [
        ({"test_case_id": "TC-002", "observed": "count=1", "status": "passed"}, "obs.json", False),
        ({"test_case_id": "TC-001", "observed": "", "status": "passed"}, "obs.json", False),
        ({"test_case_id": "TC-001", "observed": "count=1", "status": "failed"}, "obs.json", False),
        ({"test_case_id": "TC-001", "observed": "count=1", "status": "passed"}, "obs.json", True),
        ({}, "../outside.json", False),
    ]:
        source.write_text(json.dumps(result), encoding="utf8")
        digest = "0" * 64 if corrupt else hashlib.sha256(source.read_bytes()).hexdigest()
        manifest.write_text(json.dumps({"TC-001": {"file": file, "sha256": digest}}), encoding="utf8")
        assert check_observations(checked, manifest)
