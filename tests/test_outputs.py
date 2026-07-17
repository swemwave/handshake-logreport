import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")

# Expected summary of the shipped /app/access.log:
#   * 6 non-empty request records
#   * 3 distinct client IPs (192.168.0.1, 192.168.0.2, 10.0.0.5)
#   * /index.html is requested 3 times - more than any other path
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_report_is_json_object_with_exact_keys():
    """Criterion 1: /app/report.json is a valid JSON object containing exactly
    the keys total_requests, unique_ips, and top_path."""
    assert REPORT_PATH.is_file(), "no /app/report.json file found"
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report) == EXPECTED_KEYS, (
        f"expected exactly the keys {sorted(EXPECTED_KEYS)}, got {sorted(report)}"
    )


def test_total_requests_is_int_and_correct():
    """Criterion 2: total_requests is an integer equal to the number of
    non-empty request records in the access log (6)."""
    report = _load_report()
    assert type(report["total_requests"]) is int, "total_requests must be an integer"
    assert report["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, got {report['total_requests']}"
    )


def test_unique_ips_is_int_and_correct():
    """Criterion 3: unique_ips is an integer equal to the number of distinct
    client IP addresses in the access log (3)."""
    report = _load_report()
    assert type(report["unique_ips"]) is int, "unique_ips must be an integer"
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {report['unique_ips']}"
    )


def test_top_path_is_str_and_correct():
    """Criterion 4: top_path is a string containing the request path that occurs
    most often in the access log, across all HTTP methods (/index.html)."""
    report = _load_report()
    assert type(report["top_path"]) is str, "top_path must be a string"
    assert report["top_path"] == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {report['top_path']!r}"
    )
