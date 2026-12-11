import subprocess
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check-python-api.sh"


def test_initial_api_evidence_ignores_temporary_paths(tmp_path):
    package = tmp_path / "openplexapi"
    package.mkdir()
    (package / "__init__.py").write_text("def fetch(value: int) -> int:\n    return value\n")
    reports = []
    for number in range(2):
        report = tmp_path / f"report-{number}.json"
        result = subprocess.run(
            [str(SCRIPT), str(package), "initial", "-", str(report),
             str(tmp_path / f"result-{number}.txt"), str(tmp_path / f"digest-{number}.txt")],
            capture_output=True, text=True, timeout=20,
        )
        assert result.returncode == 0, result.stderr
        reports.append(report.read_bytes())
    assert reports[0] == reports[1]
    (package / "__init__.py").write_text("def fetch(value: str) -> str:\n    return value\n")
    report = tmp_path / "changed.json"
    result = subprocess.run(
        [str(SCRIPT), str(package), "initial", "-", str(report),
         str(tmp_path / "changed.txt"), str(tmp_path / "changed.sha")],
        capture_output=True, text=True, timeout=20,
    )
    assert result.returncode == 0, result.stderr
    assert report.read_bytes() != reports[0]
