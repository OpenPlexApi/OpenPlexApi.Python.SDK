import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "scripts" / "version-gate.sh"
DIGEST = hashlib.sha256(b"fixture").hexdigest()


def run_gate(tmp_path, *, baseline, version, result="compatible", required="patch", spec_bump="none", commit_bump="none"):
    evidence = tmp_path / "impact.json"
    evidence.write_text(json.dumps({
        "reviewed": True,
        "candidateVersion": version,
        "baselineVersion": baseline,
        "specSha256": DIGEST,
        "configurationSha256": DIGEST,
        "sourceTreeSha256": DIGEST,
        "apiAssessment": result,
        "apiEvidenceSha256": DIGEST,
        "requiredBump": required,
    }))
    return subprocess.run(
        [str(GATE), str(evidence), baseline, version, result, DIGEST, DIGEST, DIGEST, spec_bump, commit_bump],
        capture_output=True,
        text=True,
    )


def test_first_release_requires_explicit_reviewed_initial_assessment(tmp_path):
    assert run_gate(tmp_path, baseline="initial", version="0.1.0", result="initial-reviewed", required="minor").returncode == 0
    assert run_gate(tmp_path, baseline="initial", version="0.1.0", result="initial-review-required", required="minor").returncode != 0


def test_sdk_only_fix_needs_patch_without_spec_bump(tmp_path):
    assert run_gate(tmp_path, baseline="0.1.0", version="0.1.1", required="patch").returncode == 0

def test_spec_patch_floor_cannot_be_ignored(tmp_path):
    assert run_gate(tmp_path, baseline="0.1.0", version="0.1.1", required="none", spec_bump="patch").returncode == 0
    assert run_gate(tmp_path, baseline="0.1.0", version="0.1.0", required="none", spec_bump="patch").returncode != 0
    assert run_gate(tmp_path, baseline="0.1.0", version="0.1.0", required="patch").returncode != 0


def test_no_change_does_not_allow_release(tmp_path):
    assert run_gate(tmp_path, baseline="0.1.0", version="0.1.1", required="none").returncode != 0


def test_breaking_api_requires_major_and_commit_cannot_lower_bump(tmp_path):
    assert run_gate(tmp_path, baseline="0.1.0", version="1.0.0", result="breaking", required="patch").returncode == 0
    assert run_gate(tmp_path, baseline="0.1.0", version="1.0.0", result="breaking", required="patch", commit_bump="none").returncode == 0
    assert run_gate(tmp_path, baseline="0.1.0", version="1.0.0", result="breaking", required="patch", commit_bump="minor").returncode == 0
    assert run_gate(tmp_path, baseline="0.1.0", version="0.1.1", result="breaking", required="patch").returncode != 0
    assert run_gate(tmp_path, baseline="0.1.0", version="0.2.0", result="breaking", required="minor").returncode != 0
