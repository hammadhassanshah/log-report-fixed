import json
from pathlib import Path

REPORT = Path("/app/report.json")


def read_report():
    assert REPORT.exists(), "no report.json found at /app/report.json"
    with REPORT.open() as f:
        return json.load(f)


def test_report_is_valid_json_object():
    """Success criterion 1: report.json is a single JSON object with exactly the three required keys."""
    data = read_report()
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, \
        f"expected exactly total_requests, unique_ips, top_path; got {sorted(data.keys())}"


def test_total_requests():
    """Success criterion 2: total_requests equals the number of non-empty request lines (6)."""
    data = read_report()
    assert data["total_requests"] == 6, f"expected 6, got {data['total_requests']}"


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    data = read_report()
    assert data["unique_ips"] == 3, f"expected 3, got {data['unique_ips']}"


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested path (/index.html)."""
    data = read_report()
    assert data["top_path"] == "/index.html", f"expected /index.html, got {data['top_path']}"
