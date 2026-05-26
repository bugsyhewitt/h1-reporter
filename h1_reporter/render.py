"""Renderers: HackerOne-markdown and JSON.

``render_h1md`` produces a stable, deterministic markdown body suitable for
pasting into a HackerOne report. ``render_json`` produces the machine-readable
equivalent. Both are pure functions of their input -- given the same findings
they always produce byte-identical output, which is what lets downstream tools
pin fixtures against them.
"""

from __future__ import annotations

import json
from typing import Iterable

from h1_reporter.models import Finding


def render_json(findings: Iterable[Finding], *, indent: int = 2) -> str:
    """Render findings to a JSON document.

    The document has a ``finding_count`` and a ``findings`` array, each element
    being the dict form of a :class:`Finding`.
    """
    items = [f.to_dict() for f in findings]
    payload = {
        "finding_count": len(items),
        "findings": items,
    }
    return json.dumps(payload, indent=indent)


def _render_finding(index: int, f: Finding) -> list[str]:
    lines: list[str] = []
    lines.append(f"## Finding {index}: {f.title}")
    lines.append("")
    lines.append(f"**Severity:** {f.severity.upper()}")
    lines.append("")
    if f.description:
        lines.append("### Description")
        lines.append("")
        lines.append(f.description)
        lines.append("")
    if f.reproduction_steps:
        lines.append("### Steps to reproduce")
        lines.append("")
        for step_no, step in enumerate(f.reproduction_steps, start=1):
            lines.append(f"{step_no}. {step}")
        lines.append("")
    if f.business_impact:
        lines.append("### Business impact")
        lines.append("")
        lines.append(f.business_impact)
        lines.append("")
    if f.evidence:
        lines.append("### Evidence")
        lines.append("")
        for snippet in f.evidence:
            lines.append("```")
            lines.append(snippet)
            lines.append("```")
            lines.append("")
    return lines


def render_h1md(findings: Iterable[Finding], *, title: str = "Security findings") -> str:
    """Render findings to HackerOne-flavored markdown.

    Findings are emitted most-severe first. Output always ends with a single
    trailing newline so it concatenates cleanly into a report file.
    """
    items = sorted(findings, key=lambda f: f.severity_rank)
    lines: list[str] = []
    lines.append(f"# {title}")
    lines.append("")
    lines.append(f"**Total findings:** {len(items)}")
    lines.append("")

    if not items:
        lines.append("_No findings._")
        return "\n".join(lines) + "\n"

    for index, f in enumerate(items, start=1):
        lines.extend(_render_finding(index, f))

    # Collapse the trailing blank line into a single terminal newline.
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines) + "\n"
