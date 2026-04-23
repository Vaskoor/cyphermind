import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from app.reporting.exporters import sort_findings, to_markdown, to_json, _counts


def test_severity_sorting():
    findings = [
        {"title": "Low one", "severity": "low"},
        {"title": "Critical one", "severity": "critical"},
        {"title": "High one", "severity": "high"},
    ]
    ordered = sort_findings(findings)
    assert [f["title"] for f in ordered] == ["Critical one", "High one", "Low one"]


def test_markdown_sections():
    md = to_markdown({"name": "Alpha", "scope": "api.example.com", "date": "2026-04-20"},
                     [{"title": "Open S3 bucket", "severity": "high", "remediation": "enable block-public-access"}])
    assert "# Security Assessment Report" in md
    assert "Open S3 bucket" in md
    assert "enable block-public-access" in md


def test_json_counts():
    data = json.loads(to_json({"name": "X"}, [
        {"title": "a", "severity": "high"},
        {"title": "b", "severity": "high"},
        {"title": "c", "severity": "low"},
    ]))
    assert data["counts"] == {"critical": 0, "high": 2, "medium": 0, "low": 1, "info": 0}
