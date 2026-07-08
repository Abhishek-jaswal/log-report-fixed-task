import json
from pathlib import Path


def load_report():
    """Load the generated report."""
    report = Path("/app/report.json")
    assert report.exists(), "report.json was not created"
    with report.open() as f:
        return json.load(f)


def test_total_requests():
    """Success Criterion 1: Report contains the correct total number of requests."""
    report = load_report()
    assert report["total_requests"] == "total"


def test_unique_ips():
    """Success Criterion 2: Report contains the correct number of unique client IPs."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success Criterion 3: Report contains the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"