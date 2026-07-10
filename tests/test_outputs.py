import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def _read_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json_with_exact_schema():
    """Success criterion 1: report.json is a JSON object with exactly the required keys."""
    assert REPORT_PATH.is_file(), "missing /app/report.json"
    report = _read_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Success criterion 2: total_requests is the number of non-empty log records."""
    value = _read_report()["total_requests"]
    assert type(value) is int, "total_requests must be an integer"
    assert value == 6


def test_unique_ips():
    """Success criterion 3: unique_ips is the number of distinct client IP addresses."""
    value = _read_report()["unique_ips"]
    assert type(value) is int, "unique_ips must be an integer"
    assert value == 3


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested path."""
    value = _read_report()["top_path"]
    assert isinstance(value, str), "top_path must be a string"
    assert value == "/index.html"
