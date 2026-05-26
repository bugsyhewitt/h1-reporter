"""Renderer tests, including a byte-for-byte fixture comparison."""

from __future__ import annotations

import json
from pathlib import Path

from h1_reporter import Finding, render_h1md, render_json

FIXTURES = Path(__file__).parent / "fixtures"


def _known_finding() -> Finding:
    return Finding(
        title="SQL injection in login form",
        severity="high",
        description=(
            "The `username` parameter is concatenated directly into a SQL "
            "query, allowing an attacker to inject arbitrary SQL."
        ),
        reproduction_steps=[
            "Navigate to /login",
            "Submit username `admin' OR '1'='1` with any password",
            "Observe authentication bypass",
        ],
        business_impact=(
            "An unauthenticated attacker can bypass authentication and read "
            "or modify any record in the database."
        ),
        evidence=["POST /login username=admin' OR '1'='1"],
    )


def test_h1md_matches_fixture_byte_for_byte():
    expected = (FIXTURES / "single_finding.h1.md").read_text()
    actual = render_h1md([_known_finding()])
    assert actual == expected


def test_h1md_empty_findings():
    out = render_h1md([])
    assert out == "# Security findings\n\n**Total findings:** 0\n\n_No findings._\n"


def test_h1md_custom_title():
    out = render_h1md([], title="tombstone credential findings")
    assert out.startswith("# tombstone credential findings\n")


def test_h1md_sorts_most_severe_first():
    findings = [
        Finding(title="low one", severity="low"),
        Finding(title="critical one", severity="critical"),
        Finding(title="medium one", severity="medium"),
    ]
    out = render_h1md(findings)
    assert out.index("critical one") < out.index("medium one") < out.index("low one")


def test_render_json_roundtrips():
    text = render_json([_known_finding()])
    data = json.loads(text)
    assert data["finding_count"] == 1
    f = data["findings"][0]
    assert f["title"] == "SQL injection in login form"
    assert f["severity"] == "high"
    assert f["reproduction_steps"][0] == "Navigate to /login"
    assert f["evidence"] == ["POST /login username=admin' OR '1'='1"]


def test_render_json_empty():
    data = json.loads(render_json([]))
    assert data == {"finding_count": 0, "findings": []}
