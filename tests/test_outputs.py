import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
EXPECTED_REPORT = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def test_report_is_valid_json_object():
    """The requested output exists and is a JSON object."""
    assert REPORT_PATH.is_file(), "no report.json file found"
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        report = json.load(report_file)
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_report_has_exact_schema_and_values():
    """The report contains the exact summary of the supplied access log."""
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        report = json.load(report_file)

    assert set(report) == set(EXPECTED_REPORT), (
        f"expected exactly these keys: {sorted(EXPECTED_REPORT)}"
    )
    assert type(report["total_requests"]) is int, "total_requests must be an integer"
    assert type(report["unique_ips"]) is int, "unique_ips must be an integer"
    assert type(report["top_path"]) is str, "top_path must be a string"
    assert report == EXPECTED_REPORT, (
        f"incorrect report: expected {EXPECTED_REPORT}, got {report}"
    )
