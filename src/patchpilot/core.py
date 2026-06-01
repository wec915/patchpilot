from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Iterable

KEYWORDS = {
    "typeerror": ("runtime type mismatch", "inspect the function receiving invalid input"),
    "valueerror": ("bad or empty input", "validate parsing and boundary cases"),
    "test": ("test failure", "re-run the narrowest failing test first"),
    "importerror": ("missing or broken import", "check packaging and module path"),
    "null": ("missing value / None path", "trace the first unguarded dereference"),
}

@dataclass(frozen=True)
class Analysis:
    summary: str
    root_cause: str
    files: tuple[str, ...]
    next_step: str


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def analyze(text: str) -> Analysis:
    t = _normalize(text).lower()
    root_cause = "general regression"
    next_step = "reproduce locally and narrow the failing surface"
    files: list[str] = []
    for needle, (cause, step) in KEYWORDS.items():
        if needle in t:
            root_cause = cause
            next_step = step
            break
    for path in re.findall(r"[A-Za-z0-9_./-]+\.(?:py|ts|tsx|js|jsx|go|rs|java|rb|md)", text):
        if path not in files:
            files.append(path)
    summary = text[:120].strip() + ("..." if len(text) > 120 else "")
    if not files:
        files = ["not identified"]
    return Analysis(summary=summary, root_cause=root_cause, files=tuple(files[:5]), next_step=next_step)


def plan(analysis: Analysis) -> list[str]:
    return [
        f"Confirm the failure is reproducible: {analysis.root_cause}.",
        f"Inspect first-pass files: {', '.join(analysis.files)}.",
        f"Make the smallest patch, then re-run the narrow test.",
        f"Document the result in a short maintainer note.",
    ]


def render_brief(analysis: Analysis) -> str:
    steps = plan(analysis)
    return "\n".join([
        "# PatchPilot brief",
        "",
        f"**Summary:** {analysis.summary}",
        f"**Likely root cause:** {analysis.root_cause}",
        f"**Files to inspect:** {', '.join(analysis.files)}",
        f"**Next step:** {analysis.next_step}",
        "",
        "## Repair checklist",
        *[f"- {item}" for item in steps],
    ])
