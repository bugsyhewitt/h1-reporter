"""h1-reporter: HackerOne-markdown report generation for the necromancer suite.

A small, dependency-free library that defines a single canonical ``Finding``
shape and renders a list of findings to either HackerOne-flavored markdown
(``render_h1md``) or JSON (``render_json``).

The goal is one report generator shared across the suite's bug-bounty-output
tools so the HackerOne submission body looks consistent regardless of which
scanner produced it.
"""

from __future__ import annotations

from h1_reporter.models import Finding
from h1_reporter.render import render_h1md, render_json

__all__ = ["Finding", "render_h1md", "render_json"]
__version__ = "0.1.0"
