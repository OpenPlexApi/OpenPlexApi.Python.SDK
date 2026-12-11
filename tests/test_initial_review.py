import hashlib
import json
import subprocess
from pathlib import Path


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def test_initial_review_output_is_accepted_by_version_gate(tmp_path):
    report = tmp_path / "api.json"
    report.write_text(json.dumps({
        "assessment": "initial-review-required",
        "griffe": "2.4.1",
        "api": {"exports": ["Client"]},
    }))
    digest = hashlib.sha256(b"test input").hexdigest()
    review = subprocess.run(
        [str(SCRIPTS / "review-initial-api.sh"), str(report), "fixture-reviewer",
         "minor", "0.1.0", digest, digest, digest],
        capture_output=True, text=True, check=True,
    )
    evidence = Path(review.stdout.strip())
    result = subprocess.run(
        [str(SCRIPTS / "version-gate.sh"), str(evidence), "initial", "0.1.0",
         "initial-reviewed", digest, digest, digest, "none", "none"],
        capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    data = json.loads(evidence.read_text())
    data["reviewed"] = False
    evidence.write_text(json.dumps(data))
    rejected = subprocess.run(
        [str(SCRIPTS / "version-gate.sh"), str(evidence), "initial", "0.1.0",
         "initial-reviewed", digest, digest, digest, "none", "none"],
        capture_output=True, text=True,
    )
    assert rejected.returncode != 0
