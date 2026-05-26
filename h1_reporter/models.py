"""The canonical Finding model shared across the necromancer suite.

A ``Finding`` is the single unit a HackerOne report is built from. It is
deliberately tool-agnostic: every scanner maps its own internal finding into
this shape before handing it to the renderer. That mapping is where each tool's
domain detail (commit hashes, opcode offsets, OWASP categories) gets folded into
the generic fields below.
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass, field
from typing import Any

# Severity ordering, lowest to highest. Used for stable sorting and for
# validating that callers pass a recognized severity. HackerOne taxonomy.
SEVERITIES: tuple[str, ...] = ("info", "low", "medium", "high", "critical")

# Sort key: critical first (highest impact at the top of a report).
_SEVERITY_RANK = {name: rank for rank, name in enumerate(reversed(SEVERITIES))}


@dataclass(slots=True)
class Finding:
    """A single security finding shaped for a HackerOne submission.

    Attributes:
        title: Short headline for the finding (becomes the section heading).
        severity: One of :data:`SEVERITIES`. Case-insensitive on input; the
            renderer normalizes it. Unknown values sort last.
        description: Prose describing what the issue is and why it matters.
        reproduction_steps: Ordered steps a triager can follow to reproduce.
            Each entry is one step; the renderer numbers them.
        business_impact: The "so what" -- the impact framing a program owner
            cares about. May be empty.
        evidence: Supporting snippets (redacted context, opcode traces, request
            / response excerpts). Each entry renders as a fenced code block.
    """

    title: str
    severity: str = "medium"
    description: str = ""
    reproduction_steps: list[str] = field(default_factory=list)
    business_impact: str = ""
    evidence: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable dict for this finding."""
        return dataclasses.asdict(self)

    @property
    def severity_rank(self) -> int:
        """Sort rank: lower is more severe. Unknown severities sort last."""
        return _SEVERITY_RANK.get(self.severity.lower(), len(SEVERITIES))
